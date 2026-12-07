"""Checks on the template itself, so a change to it can't quietly break what participants rely on."""
import importlib.util
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load_new_day(root):
    spec = importlib.util.spec_from_file_location("new_day", ROOT / "scripts" / "new_day.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ROOT = root
    return module


def ignored(path):
    """True if git would ignore this path, judged by the template's own .gitignore."""
    return subprocess.run(["git", "check-ignore", "--no-index", "-q", path], cwd=ROOT).returncode == 0


@pytest.mark.parametrize("path", ["inputs/day01.txt", "inputs/day25.txt", ".env", ".env.local", "session.txt"])
def test_inputs_and_secrets_are_ignored(path):
    assert ignored(path), f"{path} would be committed"


@pytest.mark.parametrize("path", ["inputs/README.md", "solutions/day01/solution.py", "README.md"])
def test_normal_files_are_not_ignored(path):
    assert not ignored(path), f"{path} would be left out"


def test_new_day_makes_both_files_and_keeps_existing_ones(tmp_path):
    new_day = load_new_day(tmp_path)
    made = new_day.make(7)
    assert sorted(p.name for p in made) == ["solution.py", "test_solution.py"]
    mine = tmp_path / "solutions" / "day07" / "solution.py"
    mine.write_text("my work")
    assert new_day.make(7) == []                      # nothing overwritten
    assert mine.read_text() == "my work"


def test_new_day_refuses_a_day_out_of_range(tmp_path):
    with pytest.raises(SystemExit):
        load_new_day(tmp_path).make(0)


def test_a_new_day_is_skipped_until_it_has_an_example(tmp_path):
    load_new_day(tmp_path).make(3)
    (tmp_path / "conftest.py").write_text((ROOT / "conftest.py").read_text())
    run = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", str(tmp_path / "solutions")],
                         cwd=tmp_path, capture_output=True, text=True)
    assert run.returncode == 0, run.stdout + run.stderr
    assert "2 skipped" in run.stdout


def test_the_made_solution_runs_and_asks_for_input(tmp_path):
    load_new_day(tmp_path).make(4)
    run = subprocess.run([sys.executable, str(tmp_path / "solutions" / "day04" / "solution.py")], capture_output=True, text=True)
    assert run.returncode != 0 and "inputs/day04.txt" in run.stderr


def test_no_puzzle_input_is_tracked():
    tracked = subprocess.run(["git", "ls-files", "inputs"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    assert tracked in ([], ["inputs/README.md"]), tracked


def load_make_it_mine():
    spec = importlib.util.spec_from_file_location("make_it_mine", ROOT / "scripts" / "make_it_mine.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def copy_of_template(tmp_path, remote):
    copy = tmp_path / "copy"
    shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"))
    subprocess.run(["git", "init", "-q"], cwd=copy, check=True)
    subprocess.run(["git", "remote", "add", "origin", remote], cwd=copy, check=True)
    (copy / "solutions" / "day01").mkdir()
    (copy / "solutions" / "day01" / "solution.py").write_text("mine")
    (copy / "inputs" / "day01.txt").write_text("my input")
    return copy


def test_make_it_mine_tidies_a_participants_copy(tmp_path):
    copy = copy_of_template(tmp_path, "https://github.com/someone/aoc-2026.git")
    removed = load_make_it_mine().make_it_mine(copy, "Sam", "Python")
    assert set(removed) == {".github/ISSUE_TEMPLATE", ".github/workflows/pages.yml", ".github/workflows/offline-copies.yml",
                            ".github/workflows/leaderboard.yml", "scripts/leaderboard_post.py", "tests/test_leaderboard_post.py",
                            "site", "tests/test_template.py", "scripts/build_offline.py", "requirements-offline.txt",
                            "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md"}
    assert "Sam's Advent of Code 2026" in (copy / "README.md").read_text()
    assert (copy / "solutions" / "day01" / "solution.py").read_text() == "mine"      # their work is untouched
    assert (copy / "inputs" / "day01.txt").exists() and (copy / "docs").is_dir()
    assert (copy / ".github" / "workflows" / "tests.yml").exists()                    # checks still run


def test_make_it_mine_refuses_to_run_in_the_guide_itself(tmp_path):
    copy = copy_of_template(tmp_path, "https://github.com/cyberdudeuk/dsit-aoc-2026.git")
    with pytest.raises(SystemExit):
        load_make_it_mine().make_it_mine(copy, "Sam", "Python")
    assert (copy / "CONTRIBUTING.md").exists()


@pytest.mark.parametrize("bad", ["", "<script>", "x" * 61, "a\nb"])
def test_make_it_mine_refuses_odd_names(tmp_path, bad):
    copy = copy_of_template(tmp_path, "https://github.com/someone/aoc-2026.git")
    with pytest.raises(SystemExit):
        load_make_it_mine().make_it_mine(copy, bad, "Python")


def test_the_guide_never_links_to_a_file_make_it_mine_removes():
    """After make_it_mine.py, docs/ must still work: no relative link to a file it deletes (found 1 Dec 2026)."""
    import re
    gone = load_make_it_mine().GUIDE_ONLY
    broken = [(md.name, target) for md in (ROOT / "docs").glob("*.md")
              for target in re.findall(r"\]\((\.\./[^)#]+)", md.read_text())
              if any(target.removeprefix("../").startswith(g) for g in gone)]
    assert broken == [], broken


def test_the_page_workflow_only_runs_in_the_guide_repo():
    """A participant's copy must never try to publish Pages: it would fail and show a red cross on day 1."""
    text = (ROOT / ".github" / "workflows" / "pages.yml").read_text()
    assert "if: github.repository == 'cyberdudeuk/dsit-aoc-2026'" in text


def test_the_page_loads_nothing_from_other_sites():
    """The page's security policy allows only its own files; no external scripts, fonts or images."""
    import re
    html = (ROOT / "site" / "index.html").read_text()
    assert "default-src 'none'; script-src 'self'" in html
    assert not re.search(r'<(script|link|img)[^>]+(src|href)="https?://', html)
    assert "<script>" not in html                         # no inline scripts


def test_struck_words_are_announced_as_crossed_out():
    """Screen readers ignore strikethrough, so 'GitHub for Dummies non-Nerds' was read as an insult (found 2 Dec 2026)."""
    import re
    html = (ROOT / "site" / "index.html").read_text()
    struck = re.findall(r"<s\b[^>]*>(.*?)</s>", html)
    assert struck and all("crossed out" in s for s in struck), struck


def test_the_page_explains_what_dsit_aoc_is_before_the_steps():
    """The front page assumed everyone knew what 'DSIT AoC 2026' meant (found 2 Dec 2026)."""
    html = (ROOT / "site" / "index.html").read_text()
    about = html.find('id="about"')
    assert about != -1 and about < html.find('id="non-nerds"') and about < html.find('id="steps"')
    assert 'href="#about"' in html[:about]                       # reachable from the hero and the menu
    section = html[about:html.find("</section>", about)]
    for needed in ("Purpose", "Aims", "Goals", "Objectives", "1 to 20 December",
                   "github-repos-asset-catalogue", "AI-free", "Eric Wastl"):
        assert needed in section, needed


def test_published_words_never_use_the_old_directorate_name_or_an_email():
    """The directorate's old name must not appear, and contact is by form only (standing rules)."""
    import re
    files = [ROOT / "README.md", *ROOT.glob("site/*.html"), *ROOT.glob("docs/*.md")]
    for f in files:
        text = f.read_text()
        assert "OCDO" not in text and "Chief Data Officer" not in text, f
        emails = [e for e in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", text)
                  if not e.endswith("@users.noreply.github.com")]   # GitHub's placeholder address is fine
        assert not emails, (f, emails)


def test_the_menu_hides_before_it_can_push_the_theme_button_off_the_bar():
    """At 1100px the seven-item menu pushed the theme button outside the bar (found 2 Dec 2026)."""
    import re
    css = (ROOT / "site" / "style.css").read_text()
    m = re.search(r"@media \(max-width: (\d+)px\) \{ nav\.top \{ display: none; \} \}", css)
    assert m and int(m.group(1)) >= 1240, m and m.group(1)


def test_the_campaign_runs_learn_do_prove_and_links_each_part():
    """The overarching campaign is 'Learn it. Do it. Prove it.' (2 Dec 2026); each part must lead somewhere real."""
    import re
    html = (ROOT / "site" / "index.html").read_text()
    camp = html[html.find('id="campaign"'):]
    camp = camp[:camp.find("</section>")]
    assert "Learn it." in camp and "Do it." in camp and "Prove it." in camp
    for target in ("#non-nerds", "#steps", "#prove"):
        assert f'href="{target}"' in camp and f'id="{target[1:]}"' in html, target
    assert html.find('id="campaign"') < html.find('id="about"')   # straight after the hero


def test_prove_it_names_the_certifications_and_the_closing_date():
    html = (ROOT / "site" / "index.html").read_text()
    prove = html[html.find('id="prove"'):]
    prove = prove[:prove.find("</section>")]
    for needed in ("31 December 2026", "One Big Thing", "get-tech-certified"):
        assert needed in prove, needed
    certs = prove[prove.find('class="certs"'):prove.find("</ul>", prove.find('class="certs"'))]
    for cert in ("GH-900 GitHub Foundations", "GH-300 GitHub Copilot", "GH-200 GitHub Actions", "GH-500 GitHub Advanced Security"):
        assert f"<strong>{cert}</strong>" in certs, cert


def test_every_profession_section_lists_more_than_just_digital():
    import re
    html = (ROOT / "site" / "index.html").read_text()
    sec = html[html.find('id="professions"'):]
    sec = sec[:sec.find("</section>")]
    assert len(re.findall(r'class="glass prof reveal"', sec)) >= 10


def test_the_menu_never_grows_past_seven_items():
    """Each extra menu item risks pushing the theme button off the bar (see the 1240px check)."""
    import re
    html = (ROOT / "site" / "index.html").read_text()
    nav = html[html.find('<nav class="top"'):html.find("</nav>")]
    assert len(re.findall(r"<li>", nav)) <= 7


def unlock_message(iso):
    """Run the page's own unlockMessage for a moment in time, with Node (preinstalled on GitHub's runners)."""
    node = shutil.which("node")
    if not node:
        pytest.fail("Node is needed to check the countdown")
    src = (ROOT / "site" / "app.js").read_text(encoding="utf-8")
    start = src.index("function unlockMessage(now)")
    end = src.index("\n  }\n", start) + 4
    script = src[start:end] + f"\nprocess.stdout.write(unlockMessage(new Date({iso!r})));"
    return subprocess.run([node, "-e", script], capture_output=True, text=True, check=True).stdout


@pytest.mark.parametrize("iso, expected", [
    ("2026-11-30T12:00:00Z", "Puzzles unlock daily from 1 December"),
    ("2026-12-01T04:00:00Z", "Next puzzle unlocks in 01:00:00"),
    ("2026-12-11T06:00:00Z", "Next puzzle unlocks in 23:00:00"),
    ("2026-12-12T04:59:59Z", "Next puzzle unlocks in 00:00:01"),
    ("2026-12-12T05:00:00Z", "All 12 puzzles are out"),
    ("2026-12-20T23:00:00Z", "All 12 puzzles are out"),
    ("2026-12-21T00:00:00Z", "The DSIT challenge has finished"),
    ("2027-01-05T12:00:00Z", "Puzzles unlock daily from 1 December"),
])
def test_the_countdown_stops_after_the_twelfth_puzzle(iso, expected):
    # Defect: the countdown promised a new puzzle every day to 25 December, but there have been 12 since 2025
    assert unlock_message(iso).startswith(expected)


def test_a_participants_copy_passes_its_own_tests(tmp_path):
    # Defect: from 2 December, a copy tidied by make_it_mine.py kept the guide's own checks, which read site/;
    # site/ was gone, so 19 tests failed and the copy showed a red cross on day 1
    copy = copy_of_template(tmp_path, "https://github.com/someone/aoc-2026.git")
    (copy / "solutions" / "day01" / "solution.py").unlink()
    (copy / "solutions" / "day01").rmdir()
    load_make_it_mine().make_it_mine(copy, "Sam", "Python")
    # Fail here, rather than run this file again inside the copy (which would recurse)
    assert not (copy / "tests" / "test_template.py").exists(), "the guide's own checks were left in the copy"
    run = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=copy,
                         capture_output=True, text=True)
    assert run.returncode == 0, run.stdout[-2000:]

def is_over(ends, iso):
    """Run the page's own isOver for a date and a moment in time, with Node."""
    node = shutil.which("node")
    if not node:
        pytest.fail("Node is needed to check the dated lines")
    src = (ROOT / "site" / "app.js").read_text(encoding="utf-8")
    start = src.index("function isOver(ends, now)")
    end = src.index("\n  }\n", start) + 4
    script = src[start:end] + f"\nprocess.stdout.write(String(isOver({ends!r}, new Date({iso!r}))));"
    return subprocess.run([node, "-e", script], capture_output=True, text=True, check=True).stdout == "true"


@pytest.mark.parametrize("ends, iso, over", [
    ("2026-12-31", "2026-12-31T23:59:59Z", False),
    ("2026-12-31", "2027-01-01T00:00:00Z", True),
    ("2026-12-20", "2026-12-20T12:00:00Z", False),
    ("2026-12-20", "2026-12-21T00:00:00Z", True),
    ("2027-02-26", "2027-02-27T00:00:01Z", True),
    ("not a date", "2030-01-01T00:00:00Z", False),
])
def test_a_dated_line_switches_the_day_after_it_ends(ends, iso, over):
    # Defect: dated lines (20 December, 31 December, 26 February) stayed in the present tense after they passed
    assert is_over(ends, iso) is over


STALE_PRONE = [
    ("2026-12-31", "A free GitHub certification through Get Tech Certified, until 31 December."),
    ("2026-12-20", "runs"),
    ("2026-12-31", "It's free for public servants until 31 December 2026."),
    ("2026-12-31", "offers"),
    ("2026-12-31", "Each course sets its own registration, voucher and exam deadlines"),
    ("2027-02-26", "runs"),
]


@pytest.mark.parametrize("ends, words", STALE_PRONE)
def test_every_line_that_names_a_closing_date_changes_by_itself(ends, words):
    # Defect: dated lines stayed in the present tense after their date had passed
    html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
    assert re.search(r'data-ends="' + ends + r'" data-after="[^"<>]+">' + re.escape(words), html), words


def test_every_dated_line_has_a_real_date_and_plain_replacement_text():
    # Defect guard: a mistyped date would silently never switch; markup in data-after would be shown as text
    html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
    pairs = re.findall(r'data-ends="([^"]*)" data-after="([^"]*)"', html)
    assert len(pairs) == html.count("data-ends=") >= 6
    for ends, after in pairs:
        assert re.fullmatch(r"20\d\d-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])", ends), ends
        assert after.strip() and "<" not in after and "&lt;" not in after


def load_build_offline():
    spec = importlib.util.spec_from_file_location("build_offline", ROOT / "scripts" / "build_offline.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_offline_copy_is_one_file_with_everything_inline():
    # Defect: the SharePoint copies were made by hand and drifted from the live page after #14 merged
    import datetime
    html = load_build_offline().build_html(ROOT / "site", datetime.date(2026, 12, 4))
    assert not re.search(r'(?:src|href)="(?!https?:|#|data:|mailto:)', html)       # nothing left to fetch
    assert html.count("Content-Security-Policy") == 1 and "script-src 'unsafe-inline'" in html
    assert "connect-src" not in html and "default-src 'none'" in html               # still no network at all
    assert "function unlockMessage(now)" in html and "function isOver(ends, now)" in html
    assert "built 4 December 2026" in html and 'href="https://cyberdudeuk.github.io/dsit-aoc-2026/"' in html
    assert html.count("<script>") == 2 and "</script" not in html.split("<script>")[2].rsplit("</script>", 1)[0]


def test_the_offline_copy_refuses_a_page_it_cannot_inline(tmp_path):
    # Negative check: if the page's structure changes, the build stops rather than shipping a broken copy
    site = tmp_path / "site"
    shutil.copytree(ROOT / "site", site)
    page = site / "index.html"
    page.write_text(page.read_text().replace('<script src="app.js"></script>', '<script src="main.js"></script>'))
    with pytest.raises(SystemExit):
        load_build_offline().build_html(site, __import__("datetime").date(2026, 12, 4))


def test_the_offline_workflow_only_runs_in_the_guide_repo_and_pins_everything():
    text = (ROOT / ".github" / "workflows" / "offline-copies.yml").read_text()
    assert "if: github.repository == 'cyberdudeuk/dsit-aoc-2026'" in text
    assert "permissions:\n  contents: read" in text
    uses = re.findall(r"uses: (\S+)", text)
    assert uses and all(re.fullmatch(r"[\w-]+/[\w-]+@[0-9a-f]{40}", u) for u in uses), uses
    assert "--require-hashes" in text
    reqs = (ROOT / "requirements-offline.txt").read_text()
    assert reqs.count("==") == reqs.count("--hash=sha256:") >= 2


def test_feedback_is_three_questions_and_asks_for_nothing_personal():
    # Finding 10: impact measured without tracking; a public form must never ask for personal details
    form = (ROOT / ".github" / "ISSUE_TEMPLATE" / "feedback.yml").read_text()
    assert len(re.findall(r"^  - type: (?:dropdown|textarea|input|checkboxes)$", form, re.M)) == 3
    labels = " ".join(re.findall(r"^      label: (.+)$", form, re.M)).lower()
    assert not any(w in labels for w in ("name", "email", "team", "department", "grade"))
    html = (ROOT / "site" / "index.html").read_text()
    assert 'issues/new?template=feedback.yml"' in html


def test_daily_routine_says_where_the_terminal_is_and_what_success_looks_like():
    """Defect, Dec 2026: a first-time participant was stuck on 4.1 because it said "run in the terminal" without
    saying how to open one in Codespaces or what should appear. Keep both in the step."""
    doc = (ROOT / "docs" / "04-daily-routine.md").read_text()
    step = doc[doc.index("## 4.1"):doc.index("## 4.2")]
    for needed in ("New Terminal", "Made solutions/day01/solution.py", "If it didn't work"):
        assert needed in step, f"4.1 no longer says: {needed}"


SLACK_CHANNEL = "https://dsitaoc.slack.com/archives/C0837KX20P2"


@pytest.mark.parametrize("path", ["site/index.html", "README.md", "docs/06-share-and-get-help.md"])
def test_guide_links_to_the_slack_channel_but_never_publishes_an_invite(path):
    """Dec 2026: the guide named #all-dsit-aoc but never linked to it or said how to join. Keep the link, and keep
    shared invite links off this public repository: publishing one lets anyone join, which is the organisers' call."""
    text = (ROOT / path).read_text()
    assert SLACK_CHANNEL in text, f"{path} no longer links to #all-dsit-aoc"
    assert "shared_invite" not in text and "join.slack.com" not in text, f"{path} publishes a Slack invite link"
