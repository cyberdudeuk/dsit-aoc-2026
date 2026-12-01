"""Tests for day 0, using the worked example. Run with:  python -m pytest solutions/day00"""

EXAMPLE = """\
1
2

3
4
5
"""


def test_part1(solution):
    assert solution.part1(EXAMPLE) == 15


def test_part2(solution):
    assert solution.part2(EXAMPLE) == 12
