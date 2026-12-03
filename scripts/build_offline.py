"""Build the offline copies of the guide page: one self-contained HTML file and an A4 PDF.

Some colleagues can't reach GitHub Pages from work, so a copy of the guide lives in a shared folder.
This builds both copies from site/ so they never drift from the live page. The workflow
.github/workflows/offline-copies.yml runs it on every change to site/ and attaches both files to the run.

    python scripts/build_offline.py --out offline            # HTML and PDF (needs Playwright)
    python scripts/build_offline.py --out offline --no-pdf   # HTML only, no extra installs

Guide repository only: make_it_mine.py removes this file from a participant's copy.
"""
import argparse
import datetime
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIVE = "https://cyberdudeuk.github.io/dsit-aoc-2026/"
NAME = "dsit-aoc-2026-guide"
# Everything is inline in the offline file, so the policy allows inline code and nothing from anywhere else.
CSP = ("default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; "
       "base-uri 'none'; form-action 'none'")


def uk_date(day):
    return f"{day.day} {day:%B %Y}"


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f"Expected exactly one {old!r} in site/index.html, so the offline copy can't be built safely")
    return text.replace(old, new)


def build_html(site, day):
    """Return the guide as one self-contained HTML document, with a note saying it's a saved copy."""
    html = (site / "index.html").read_text(encoding="utf-8")

    def code(name):
        return (site / name).read_text(encoding="utf-8").replace("</script", "<\\/script")

    html = replace_once(html, '<link rel="stylesheet" href="style.css">',
                        "<style>\n" + (site / "style.css").read_text(encoding="utf-8").replace("</style", "<\\/style") + "\n</style>")
    html = replace_once(html, '<script src="theme.js"></script>', "<script>\n" + code("theme.js") + "\n</script>")
    html = replace_once(html, '<script src="app.js"></script>', "<script>\n" + code("app.js") + "\n</script>")
    html, n = re.subn(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">',
                      f'<meta http-equiv="Content-Security-Policy" content="{CSP}">', html)
    if n != 1:
        raise SystemExit("Expected exactly one security policy in site/index.html")
    note = ('<div role="note" style="background:#fff7d6;color:#3a2e00;padding:10px 16px;'
            'font:15px/1.4 system-ui,sans-serif;text-align:center">Saved copy of the guide for colleagues who '
            f'cannot reach GitHub Pages, built {uk_date(day)}. The live version is at '
            f'<a href="{LIVE}">cyberdudeuk.github.io/dsit-aoc-2026</a>.</div>')
    html, n = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + note, html, count=1)
    if n != 1:
        raise SystemExit("No <body> tag in site/index.html")
    left = re.findall(r'(?:src|href)="(?!https?:|#|data:|mailto:)([^"]+)"', html)
    if left:
        raise SystemExit(f"The offline copy still points at local files: {left}")
    return html


PRINT_CSS = (
    "*{animation:none!important;transition:none!important;backdrop-filter:none!important;"
    "-webkit-backdrop-filter:none!important;box-shadow:none!important}"
    ".reveal{opacity:1!important;transform:none!important} header{position:static!important}"
    "html,body{background:#f7f8fc!important;background-image:none!important}"
    "body::before,body::after,.liquid,.snow,#unlock{display:none!important}"
    "article,li,details,table,tr,figure,pre,[class*=card],[class*=step]{break-inside:avoid}"
    "h2,h3{break-after:avoid}"
)


def build_pdf(html_path, pdf_path):
    """Print the offline HTML to A4. Background layers are hidden: they make the PDF about ten times bigger."""
    from playwright.sync_api import sync_playwright  # only needed for the PDF

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        page.emulate_media(media="screen", color_scheme="light")
        page.goto(html_path.resolve().as_uri(), wait_until="load")
        page.evaluate("document.documentElement.setAttribute('data-theme','light');"
                      "document.querySelectorAll('details').forEach(d => d.open = true)")
        page.add_style_tag(content=PRINT_CSS)
        page.wait_for_timeout(500)
        page.pdf(path=str(pdf_path), format="A4", print_background=True, scale=0.78,
                 margin={"top": "12mm", "bottom": "14mm", "left": "10mm", "right": "10mm"},
                 display_header_footer=True, header_template="<span></span>",
                 footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#666">'
                                 "Code in the open this December: DSIT Advent of Code 2026 guide · "
                                 'cyberdudeuk.github.io/dsit-aoc-2026 · page <span class="pageNumber"></span> '
                                 'of <span class="totalPages"></span></div>')
        browser.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default="offline", help="folder to write the copies to")
    parser.add_argument("--date", help="build date as YYYY-MM-DD (default: today, UTC)")
    parser.add_argument("--no-pdf", action="store_true", help="build only the HTML")
    args = parser.parse_args(argv)
    day = (datetime.date.fromisoformat(args.date) if args.date
           else datetime.datetime.now(datetime.timezone.utc).date())
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    html_path = out / f"{NAME}.html"
    html_path.write_text(build_html(ROOT / "site", day), encoding="utf-8")
    print(f"Wrote {html_path}")
    if not args.no_pdf:
        pdf_path = out / f"{NAME}.pdf"
        build_pdf(html_path, pdf_path)
        print(f"Wrote {pdf_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
