from advent_of_code_2026.day9_solver import Day9Solver, Trace
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day9Solver()


def input_text() -> str:
    return day_input_text(9)


example_text_for_parse = """F-..7
|#..|
L-..J
"""


example_text1 = """...#..
......
F...F.
L..7..
......
...#..
"""

example_text2 = """F-7
|#|
L-J
"""

example_text3 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""


def test_parse():
    solver = solver_for_day
    actual = solver.parse(example_text_for_parse)
    expected = [
        [
            Trace.RightDown,
            Trace.Horizontal,
            Trace.Damaged,
            Trace.Damaged,
            Trace.LeftDown,
        ],
        [
            Trace.Vertical,
            Trace.Obstruction,
            Trace.Damaged,
            Trace.Damaged,
            Trace.Vertical,
        ],
        [Trace.RightUp, Trace.Horizontal, Trace.Damaged, Trace.Damaged, Trace.LeftUp],
    ]
    assert actual == expected


def test_part1_on_example1():
    solver = solver_for_day
    actual = solver.solve(example_text1, DayPart.Part1)
    expected = "290521"
    assert actual == expected


def test_part1_on_example2():
    solver = solver_for_day
    actual = solver.solve(example_text2, DayPart.Part1)
    expected = "50104"
    assert actual == expected


def test_part1_on_example3():
    solver = solver_for_day
    actual = solver.solve(example_text3, DayPart.Part1)
    expected = "1853455"
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part1)
    expected = "8070255489"
    assert actual == expected


def test_part2_on_example1():
    solver = solver_for_day
    actual = solver.solve(example_text1, DayPart.Part2)
    expected = "662985"
    assert actual == expected


def test_part2_on_example3():
    solver = solver_for_day
    actual = solver.solve(example_text3, DayPart.Part2)
    expected = "2663193"
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part2)
    expected = "8748173892"
    assert actual == expected
