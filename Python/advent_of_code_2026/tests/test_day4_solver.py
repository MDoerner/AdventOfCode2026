import time

from advent_of_code_2026.day4_solver import Day4Solver
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day4Solver()


def input_text() -> str:
    return day_input_text(4)


example_text = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

example_text_2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""


def test_parse():
    solver = solver_for_day
    actual = solver.parse(example_text)
    expected = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
    assert actual == expected


def test_part1_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    expected = "16"
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    input = input_text()
    start = time.perf_counter()
    actual = solver.solve(input, DayPart.Part1)
    elapsed_ms = 1000 * (time.perf_counter() - start)
    print(f"{elapsed_ms:.2f} ms")
    expected = "7973"
    assert actual == expected


def test_part2_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text_2, DayPart.Part2)
    expected = "16"
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    input = input_text()
    start = time.perf_counter()
    actual = solver.solve(input, DayPart.Part2)
    elapsed_ms = 1000 * (time.perf_counter() - start)
    print(f"{elapsed_ms:.2f} ms")
    expected = "1919"
    assert actual == expected
