"""Checks on the template itself, so a change to it can't quietly break what participants rely on."""
import importlib.util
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
