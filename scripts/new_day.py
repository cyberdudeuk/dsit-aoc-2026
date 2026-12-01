"""Make the folder for a new day:  python scripts/new_day.py 7

Creates solutions/day07/solution.py and test_solution.py. It never overwrites a file that already exists, and it
doesn't download anything: paste your input into inputs/day07.txt yourself (see docs/04-daily-routine.md).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SOLUTION = '''"""Day {day}: https://adventofcode.com/2026/day/{day}

Run it on your input with:  python solutions/day{dd}/solution.py
"""
from pathlib import Path

DAY = {day}
INPUT = Path(__file__).resolve().parents[2] / "inputs" / f"day{{DAY:02d}}.txt"


def part1(text):
    return None


def part2(text):
    return None


if __name__ == "__main__":
    if not INPUT.exists():
        raise SystemExit(f"Put your puzzle input in inputs/day{{DAY:02d}}.txt first")
    text = INPUT.read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
'''

TESTS = '''"""Tests for day {day}. Type in the small worked example from the puzzle, and its answers.

Run with:  python -m pytest solutions/day{dd}
"""
import pytest

EXAMPLE = """\\
"""
PART1_ANSWER = None   # the example's answer for part 1, from the puzzle
PART2_ANSWER = None   # the example's answer for part 2, once you unlock it


def check(solution_part, expected):
    """A new day starts with no example. Until you add one, its tests are skipped, not failed, so your Actions tab
    stays green while you read the puzzle."""
    if expected is None or not EXAMPLE.strip():
        pytest.skip("add the worked example and its answer to this file")
    assert solution_part(EXAMPLE) == expected


def test_part1(solution):
    check(solution.part1, PART1_ANSWER)


def test_part2(solution):
    check(solution.part2, PART2_ANSWER)
'''


def make(day):
    if not 1 <= day <= 25:
        raise SystemExit("Give a day number from 1 to 25, for example:  python scripts/new_day.py 7")
    folder = ROOT / "solutions" / f"day{day:02d}"
    folder.mkdir(parents=True, exist_ok=True)
    made = []
    for name, template in (("solution.py", SOLUTION), ("test_solution.py", TESTS)):
        path = folder / name
        if path.exists():
            print(f"Kept {path.relative_to(ROOT)}: it already exists")
            continue
        path.write_text(template.format(day=day, dd=f"{day:02d}"))
        made.append(path)
        print(f"Made {path.relative_to(ROOT)}")
    print(f"Now paste your puzzle input into inputs/day{day:02d}.txt (git won't track it)")
    return made


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        raise SystemExit("Usage:  python scripts/new_day.py 7")
    make(int(sys.argv[1]))
