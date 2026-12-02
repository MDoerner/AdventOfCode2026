import pytest

from advent_of_code_2026.day2_solver import Day2Solver, WaypointType
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day2Solver()


def input_text() -> str:
    return day_input_text(2)


@pytest.mark.parametrize(
    "example_text, expected",
    [
        (
            "roygbv",
            [
                WaypointType.Red,
                WaypointType.Orange,
                WaypointType.Yellow,
                WaypointType.Green,
                WaypointType.Blue,
                WaypointType.Violet,
            ],
        ),
        (
            "vbgyor",
            [
                WaypointType.Violet,
                WaypointType.Blue,
                WaypointType.Green,
                WaypointType.Yellow,
                WaypointType.Orange,
                WaypointType.Red,
            ],
        ),
        (
            "vvvvvv",
            [
                WaypointType.Violet,
                WaypointType.Violet,
                WaypointType.Violet,
                WaypointType.Violet,
                WaypointType.Violet,
                WaypointType.Violet,
            ],
        ),
    ],
)
def test_parse(example_text: str, expected: list[WaypointType]):
    solver = solver_for_day
    actual = solver.parse(example_text)
    assert actual == expected


@pytest.mark.parametrize(
    "example_text, expected", [("roygbv", "11"), ("vbgyor", "30"), ("vvvvvv", "35")]
)
def test_part1_on_examples(example_text: str, expected: str) -> None:
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part1)
    expected = "3756"
    assert actual == expected


@pytest.mark.parametrize(
    "example_text, expected",
    [
        ("rybryb", "32"),
        ("vrvbvg", "33"),
        ("groovyyoyo", "55"),
        ("roygbvroygbvroygbv", "103"),
    ],
)
def test_part2_on_example(example_text: str, expected: str):
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part2)
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part2)
    expected = "6247"
    assert actual == expected
