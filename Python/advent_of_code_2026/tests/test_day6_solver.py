from advent_of_code_2026.day6_solver import Day6Solver
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day6Solver()


def input_text() -> str:
    return day_input_text(6)


example_text = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def test_parse():
    solver = solver_for_day
    actual = solver.parse(example_text)
    expected = {
        4: {1, 9},
        9: {4, 6, 2},
        2: {9, 5},
        1: {4, 6, 3},
        3: {1, 8},
        8: {3, 6, 7},
        7: {8, 5},
        5: {7, 2, 6},
        6: {1, 9, 5, 8},
    }
    assert actual == expected


def test_part1_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    expected = "6"
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part1)
    expected = "1655"
    assert actual == expected


def test_part2_on_example():
    solver = solver_for_day
    net = solver.parse(example_text)
    x, y = solver._solve_part2_for_config(((11, 20), (10, 22), (12, 20)), 7, net)  # pyright: ignore[reportPrivateUsage]
    actual = f"{x},{y}"
    expected = "12,22"
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part2)
    expected = "42,57"
    assert actual == expected
