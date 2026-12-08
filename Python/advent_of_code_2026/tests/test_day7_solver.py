import time

from advent_of_code_2026.day7_solver import (
    Day7Solver,
    Location,
    Middle,
    Offset,
)
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day7Solver()


def input_text() -> str:
    return day_input_text(7)


example_text = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""


def test_parse():
    solver = solver_for_day
    actual = solver.parse(example_text)
    expected = (
        ("A", Location((10606, 13707))),
        ("B", Offset("A", (17, -161))),
        ("C", Offset("D", (-91, 60))),
        ("E", Location((10379, 13888))),
        ("G", Offset("H", (0, 0))),
        ("SHOVEL", Middle("F", "C")),
        ("F", Location((9960, 13817))),
        ("D", Middle("E", "B")),
    )
    assert actual == expected


def test_part1_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    expected = "10185,13797"
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part1)
    expected = "17946,15472"
    assert actual == expected


def test_part2_solution_on_example():
    solver = solver_for_day
    input = solver.parse(example_text)
    actual = solver._solve_via_equations(input, "SHOVEL")  # pyright: ignore[reportPrivateUsage]
    expected = (10185, 13797)
    assert actual == expected


def test_part2_solution_on_part1():
    solver = solver_for_day
    input = solver.parse(input_text())
    actual = solver._solve_via_equations(input, "SHOVEL")  # pyright: ignore[reportPrivateUsage]
    expected = (17946, 15472)
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    input = input_text()
    start = time.perf_counter()
    actual = solver.solve(input, DayPart.Part2)
    elapsed_ms = 1000 * (time.perf_counter() - start)
    print(f"{elapsed_ms:.2f} ms")
    expected = "10489,10328"
    assert actual == expected
