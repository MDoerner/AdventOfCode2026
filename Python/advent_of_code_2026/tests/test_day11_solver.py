from advent_of_code_2026.day11_solver import Day11Solver
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day11Solver()


def input_text() -> str:
    return day_input_text(11)


example_text = """
"""


def test_parse():
    solver = solver_for_day
    actual = solver.parse(example_text)
    expected = ""
    assert actual == expected


def test_part1_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    expected = ""
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part1)
    expected = ""
    assert actual == expected


def test_part2_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part2)
    expected = ""
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part2)
    expected = ""
    assert actual == expected
