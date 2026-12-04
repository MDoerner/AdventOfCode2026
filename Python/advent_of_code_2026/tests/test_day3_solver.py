import time

import pytest

from advent_of_code_2026.day3_solver import Day3Solver
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day3Solver()


def input_text() -> str:
    return day_input_text(3)


@pytest.mark.parametrize(
    "example_text, expected",
    [
        (
            """#...#
.....
.....
.....
#...#
""",
            ({0: {0, 4}, 4: {0, 4}}, {0: {0, 4}, 4: {0, 4}}),
        ),
        (
            """#..#
.##.
.##.
#..#
""",
            (
                {0: {0, 3}, 1: {1, 2}, 2: {1, 2}, 3: {0, 3}},
                {0: {0, 3}, 1: {1, 2}, 2: {1, 2}, 3: {0, 3}},
            ),
        ),
        (
            """.....
.....
.##..
.##..
.....
""",
            ({2: {1, 2}, 3: {1, 2}}, {1: {2, 3}, 2: {2, 3}}),
        ),
    ],
)
def test_parse(example_text: str, expected: dict[int, tuple[int, ...]]):
    solver = solver_for_day
    actual = solver.parse(example_text)
    assert actual == expected


@pytest.mark.parametrize(
    "example_text, expected",
    [
        (
            """#...#
.....
.....
.....
#...#
""",
            "1",
        ),
        (
            """.#..#
.....
.....
.#..#
.....
""",
            "1",
        ),
        (
            """.....
.....
.##..
.##..
.....
""",
            "1",
        ),
        (
            """#.###
.##.#
##.##
.#.#.
.##.#
""",
            "1",
        ),
        (
            """#..#
.##.
.##.
#..#
""",
            "2",
        ),
        (
            """#...#
.....
..#.#
.....
#.#.#
""",
            "2",
        ),
        (
            """#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""",
            "2",
        ),
        (
            """.##..
.##.#
.....
#.##.
..##.
""",
            "2",
        ),
        (
            """#.#.#
.....
#.#.#
.....
#.#.#
""",
            "5",
        ),
        (
            """#####
#####
#####
#####
#####
""",
            "30",
        ),
    ],
)
def test_part1_on_examples(example_text: str, expected: str) -> None:
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    input = input_text()
    start = time.perf_counter()
    actual = solver.solve(input, DayPart.Part1)
    elapsed_ms = 1000 * (time.perf_counter() - start)
    print(f"{elapsed_ms:.2f} ms")
    expected = "345"
    assert actual == expected


@pytest.mark.parametrize(
    "example_text, expected",
    [
        (
            """#...#
.....
.....
.....
#...#
""",
            "1",
        ),
        (
            """.#...
....#
.....
#....
...#.
""",
            "1",
        ),
        (
            """....#..
.......
#......
.......
......#
.......
..#....
""",
            "1",
        ),
        (
            """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""",
            "6",
        ),
        (
            """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""",
            "6",
        ),
        (
            """#.###
.##.#
##.##
.#.#.
.##.#
""",
            "5",
        ),
        (
            """#######
#######
#######
#######
#######
#######
#######
""",
            "196",
        ),
    ],
)
def test_part2_on_examples(example_text: str, expected: str) -> None:
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part2)
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    input = input_text()
    start = time.perf_counter()
    actual = solver.solve(input, DayPart.Part2)
    elapsed_ms = 1000 * (time.perf_counter() - start)
    print(f"{elapsed_ms:.2f} ms")
    expected = "1525"
    assert actual == expected
