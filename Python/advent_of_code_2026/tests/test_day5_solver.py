import time

from advent_of_code_2026.day5_solver import (
    Backspace,
    Concatenate,
    Day5Solver,
    Divide,
    Multiply,
    Octal,
    Replace,
)
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day5Solver()


def input_text() -> str:
    return day_input_text(5)


example_text = """[9] [*9] [/2] [1->9] [oct] [bksp]
"""


def test_parse():
    solver = solver_for_day
    actual = solver.parse(example_text)
    expected = [
        Concatenate(9),
        Multiply(9),
        Divide(2),
        Replace(1, 9),
        Octal(),
        Backspace(),
    ]
    assert actual == expected


def test_part1_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    expected = "4268"
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    input = input_text()
    start = time.perf_counter()
    actual = solver.solve(input, DayPart.Part1)
    elapsed_ms = 1000 * (time.perf_counter() - start)
    print(f"{elapsed_ms:.2f} ms")
    expected = "29137"
    assert actual == expected


def test_part2_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part2)
    expected = "35332647"
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    input = input_text()
    start = time.perf_counter()
    actual = solver.solve(input, DayPart.Part2)
    elapsed_ms = 1000 * (time.perf_counter() - start)
    print(f"{elapsed_ms:.2f} ms")
    expected = "39690633"
    assert actual == expected
