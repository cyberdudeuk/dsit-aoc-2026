"""Turn your copy of the template into your own repository:  python scripts/make_it_mine.py "Your Name" python

Run it once, straight after you create your repository from the template (step 2 of the guide). It:
- replaces README.md with a short README about your solutions (the guide stays in docs/);
- removes the files that only make sense in the guide's own repository: the help forms, the guide's web page
  (site/), the workflows that publish it and build its offline copies, the offline-copy builder, the checks on the guide itself (tests/test_template.py), CONTRIBUTING.md, CODE_OF_CONDUCT.md and SECURITY.md;
- keeps everything you need: docs/, inputs/, solutions/, scripts/, tests/ and the automatic checks.

It refuses to run in the guide's own repository, and it never deletes anything in solutions/ or inputs/.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = "cyberdudeuk/dsit-aoc-2026"
GUIDE_ONLY = [".github/ISSUE_TEMPLATE", ".github/workflows/pages.yml", ".github/workflows/offline-copies.yml",
              ".github/workflows/leaderboard.yml", "scripts/leaderboard_post.py", "tests/test_leaderboard_post.py", "site",
              "tests/test_template.py", "scripts/build_offline.py", "requirements-offline.txt",
              "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md"]

README = """# {name}'s Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), written in {language}, as part of `#all-dsit-aoc`.

Each day lives in `solutions/dayNN/`. Puzzle inputs stay out of this repository, as Advent of Code asks.

Made from the [DSIT Advent of Code guide and template](https://github.com/{guide}). The step-by-step guide is in [docs/](docs/01-set-up-github.md).
"""


def origin(root):
    """The GitHub owner/name this copy was pushed to, or '' if it can't be told."""
    run = subprocess.run(["git", "remote", "get-url", "origin"], cwd=root, capture_output=True, text=True)
    match = re.search(r"github\.com[:/]([^/]+/[^/.]+?)(?:\.git)?/?$", run.stdout.strip())
    return match.group(1) if match else ""


def clean_name(text, what):
    """Allow letters, numbers, spaces and a few marks, so nothing odd ends up in the README."""
    text = text.strip()
    if not text or len(text) > 60 or not re.fullmatch(r"[\w .'+#-]+", text):
        raise SystemExit(f"Give your {what} in plain letters and numbers, up to 60 characters")
    return text


def make_it_mine(root, name, language):
    name, language = clean_name(name, "name"), clean_name(language, "language")
    if origin(root).lower() == GUIDE.lower():
        raise SystemExit("This is the guide's own repository. Run this in your copy made with 'Use this template'.")
    removed = []
    for rel in GUIDE_ONLY:
        path = root / rel
        if path.is_dir():
            shutil.rmtree(path)
            removed.append(rel)
        elif path.exists():
            path.unlink()
            removed.append(rel)
    (root / "README.md").write_text(README.format(name=name, language=language, guide=GUIDE))
    return removed


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit('Usage:  python scripts/make_it_mine.py "Your Name" python')
    gone = make_it_mine(ROOT, sys.argv[1], sys.argv[2])
    print("Wrote a new README.md" + (f" and removed {', '.join(gone)}" if gone else ""))
    print("Now commit and push:  git add -A && git commit -m \"Make it mine\" && git push")
    print("Then add the topic dsit-aoc-2026 to your repository so others can find it (docs/06-share-and-get-help.md)")
