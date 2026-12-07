"""Checks on the daily leaderboard post (scripts/leaderboard_post.py). Guide-only: make_it_mine.py removes this file."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("leaderboard_post", ROOT / "scripts" / "leaderboard_post.py")
lp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lp)

NOW = 1_800_000_000
BOARD = {"members": {
    "1": {"id": 1, "name": "Ada", "local_score": 30, "stars": 6,
          "completion_day_level": {"1": {"1": {"get_star_ts": NOW - 100}}}},
    "2": {"id": 2, "name": None, "local_score": 12, "stars": 2, "completion_day_level": {}},
}}


def test_post_ranks_by_points_and_names_anonymous_users():
    text = lp.format_post(BOARD, NOW)
    assert text.index("Ada") < text.index("anonymous user #2")
    assert "1. Ada: 30 points, 6 stars" in text


def test_one_star_is_not_stars():
    """Defect, Dec 2026: the first dry run said '1 stars'."""
    assert "anonymous user #2: 12 points, 2 stars" in lp.format_post(BOARD, NOW)
    assert lp.plural(1, "star") == "1 star" and lp.plural(1, "point") == "1 point"


def test_stars_since_counts_only_recent_stars():
    assert lp.stars_since(BOARD["members"]["1"], NOW - lp.DAY) == 1
    assert lp.stars_since(BOARD["members"]["1"], NOW) == 0


def test_without_settings_it_skips_and_sends_nothing(monkeypatch, capsys):
    for var in ("AOC_SESSION", "AOC_LEADERBOARD_ID", "SLACK_WEBHOOK_URL"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setattr(lp, "fetch", lambda *a: (_ for _ in ()).throw(AssertionError("fetched without a session")))
    lp.main()
    assert "Skipping" in capsys.readouterr().out


def test_workflow_only_runs_in_the_guide_and_is_removed_from_copies():
    workflow = (ROOT / ".github" / "workflows" / "leaderboard.yml").read_text()
    assert "github.repository == 'cyberdudeuk/dsit-aoc-2026'" in workflow
    assert "contents: read" in workflow
    mine = (ROOT / "scripts" / "make_it_mine.py").read_text()
    for path in (".github/workflows/leaderboard.yml", "scripts/leaderboard_post.py", "tests/test_leaderboard_post.py"):
        assert path in mine, f"make_it_mine.py would leave {path} in participants' copies"
