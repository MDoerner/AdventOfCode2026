from advent_of_code_2026.day10_solver import Day10Solver
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day10Solver()


def input_text() -> str:
    return day_input_text(10)


example_text = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""

example_text1 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################
"""

example_text2 = """#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################
"""

example_text3 = """#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""


def test_part1_on_example1():
    solver = solver_for_day
    actual = solver.solve(example_text1, DayPart.Part1)
    expected = "28"
    assert actual == expected


def test_part1_on_example2():
    solver = solver_for_day
    actual = solver.solve(example_text2, DayPart.Part1)
    expected = "36"
    assert actual == expected


def test_part1_on_example3():
    solver = solver_for_day
    actual = solver.solve(example_text3, DayPart.Part1)
    expected = "48"
    assert actual == expected


def test_part1_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    expected = "48384"
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part1)
    expected = "30958387200"
    assert actual == expected


def test_part2_on_example1():
    solver = solver_for_day
    actual = solver.solve(example_text1, DayPart.Part2)
    expected = "21"
    assert actual == expected


def test_part2_on_example2():
    solver = solver_for_day
    actual = solver.solve(example_text2, DayPart.Part2)
    expected = "16"
    assert actual == expected


def test_part2_on_example3():
    solver = solver_for_day
    actual = solver.solve(example_text3, DayPart.Part2)
    expected = "34"
    assert actual == expected


def test_part2_on_real_input_part1():
    solver = solver_for_day
    input = solver.parse(input_text())
    input = (input[0],)
    actual = solver.solve_part2(input)
    expected = "41"
    assert actual == expected


def test_part2_on_real_input_part2():
    solver = solver_for_day
    input = solver.parse(input_text())
    input = (input[1],)
    actual = solver.solve_part2(input)
    expected = "25"
    assert actual == expected


def test_part2_on_real_input_part3():
    solver = solver_for_day
    input = solver.parse(input_text())
    input = (input[2],)
    actual = solver.solve_part2(input)
    expected = "34"
    assert actual == expected


def test_part2_on_real_input_part4():
    solver = solver_for_day
    input = solver.parse(input_text())
    input = (input[3],)
    actual = solver.solve_part2(input)
    expected = "58"
    assert actual == expected


def test_part2_on_real_input_part5():
    solver = solver_for_day
    input = solver.parse(input_text())
    input = (input[4],)
    actual = solver.solve_part2(input)
    expected = "463"
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part2)
    expected = "935861900"
    assert actual == expected
