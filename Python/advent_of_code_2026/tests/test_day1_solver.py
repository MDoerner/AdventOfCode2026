from advent_of_code_2026.day1_solver import Day1Solver
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day1Solver()


def input_text() -> str:
    return day_input_text(1)


example_text = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def test_parse():
    solver = Day1Solver()
    actual = solver.parse(example_text)
    expected = [
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    ]
    assert actual == expected


def test_part1_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    expected = "186276"
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part1)
    expected = "122120325"
    assert actual == expected


def test_part2_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part2)
    expected = "193050"
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part2)
    expected = "134809948"
    assert actual == expected
