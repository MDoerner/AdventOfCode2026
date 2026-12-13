import time

import pytest

from advent_of_code_2026.day12_solver import Day12Solver, Direction
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day12Solver()


def input_text() -> str:
    return day_input_text(12)


parse_example_text = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##
"""

example_text = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""


def test_parse():
    solver = solver_for_day
    actual = solver.parse(parse_example_text)
    expected = {
        "T": (
            "T",
            [
                ["9", "2", "t", "t", "9"],
                ["2", "9", "2", "9", "t"],
                ["T", "T", "t", "2", "T"],
                ["t", "t", "t", "2", "9"],
                ["9", "9", "t", "9", "t"],
            ],
            [
                [False, False, True, False, False],
                [False, False, True, True, False],
                [True, True, False, True, True],
                [False, True, True, True, False],
                [False, False, True, False, False],
            ],
        ),
        "t": (
            "t",
            [
                ["t", "9", "t", "t", "9"],
                ["9", "t", "2", "t", "t"],
                ["t", "9", "t", "9", "t"],
                ["t", "t", "2", "2", "t"],
                ["9", "t", "t", "2", "9"],
            ],
            [
                [False, False, True, False, False],
                [False, False, True, True, False],
                [True, True, False, True, True],
                [False, True, True, False, False],
                [False, False, True, False, False],
            ],
        ),
    }
    assert actual == expected


@pytest.mark.parametrize(
    "room, recursion_depth, expected",
    [
        ("T", 0, "6"),
        ("t", 0, "None"),
        ("9", 0, "None"),
        ("2", 0, "None"),
        ("T", 1, "40"),
    ],
)
def test_part1_on_simplified_example(room: str, recursion_depth: int, expected: str):
    solver = solver_for_day
    input = solver.parse(example_text)
    properties = solver._recursive_room_path_properties(input, room, recursion_depth)  # pyright: ignore[reportPrivateUsage]
    actual = str(
        solver._shortest_path_length(properties, Direction.Left, Direction.Right)  # pyright: ignore[reportPrivateUsage]
    )
    assert actual == expected


def test_part1_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    expected = "19472200"
    assert actual == expected


@pytest.mark.parametrize(
    "recursion_depth",
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
)
def test_pathfinding_sufficiently_fast_on_real_input(recursion_depth: int):
    solver = solver_for_day
    solver = solver_for_day
    input = solver.parse(input_text())
    _properties_by_room = {}
    _opening_counts_by_room = {}
    elapsed_times_by_room: dict[str, float] = {}
    for room in input:
        start = time.perf_counter()
        properties = solver._recursive_room_path_properties(  # pyright: ignore[reportPrivateUsage]
            input, room, recursion_depth
        )
        elapsed = time.perf_counter() - start
        _properties_by_room[room] = properties
        _opening_counts_by_room[room] = {
            direction: len(openings) for direction, openings in properties[0].items()
        }
        elapsed_times_by_room[room] = elapsed
    assert all(elapsed <= 10 for elapsed in elapsed_times_by_room.values())


def test_part1_on_real_input():
    solver = solver_for_day
    input = input_text()
    start = time.perf_counter()
    actual = solver.solve(input, DayPart.Part1)
    elapsed_ms = 1000 * (time.perf_counter() - start)
    print(f"{elapsed_ms:.2f} ms")
    expected = "874313188251952"
    assert actual == expected
