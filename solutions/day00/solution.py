"""Day 0: a made-up warm-up puzzle that shows the layout. It isn't an Advent of Code puzzle.

The input is one whole number per line, with a blank line between groups.
Part 1: add up every number.
Part 2: find the group with the largest total.

Run it on your input with:  python solutions/day00/solution.py
"""
from pathlib import Path

DAY = 0
INPUT = Path(__file__).resolve().parents[2] / "inputs" / f"day{DAY:02d}.txt"


def groups(text):
    """Split the input into groups of numbers."""
    return [[int(line) for line in block.splitlines() if line.strip()] for block in text.strip().split("\n\n")]


def part1(text):
    return sum(sum(group) for group in groups(text))


def part2(text):
    return max(sum(group) for group in groups(text))


if __name__ == "__main__":
    if not INPUT.exists():
        raise SystemExit(f"Put your puzzle input in inputs/day{DAY:02d}.txt first")
    text = INPUT.read_text()
    print("Part 1:", part1(text))
    print("Part 2:", part2(text))
