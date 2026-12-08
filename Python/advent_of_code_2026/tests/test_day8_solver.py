import time

from advent_of_code_2026.day8_solver import Day8Solver, PasswordParameters
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day8Solver()


def input_text() -> str:
    return day_input_text(8)


example_text = """Seed: abcde
Password start: 60
Password length: 8
"""


def test_parse():
    solver = solver_for_day
    actual = solver.parse(example_text)
    expected = PasswordParameters("abcde", 60, 8)
    assert actual == expected


def test_part1_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    expected = "dceacbed"
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part1)
    expected = "pbbkcsppkvwspbtv"
    assert actual == expected


def test_part2_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part2)
    expected = "edebcaac"
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    input = input_text()
    start = time.perf_counter()
    actual = solver.solve(input, DayPart.Part2)
    elapsed_ms = 1000 * (time.perf_counter() - start)
    print(f"{elapsed_ms:.2f} ms")
    expected = "kpsctvwsckbtvwps"
    assert actual == expected
