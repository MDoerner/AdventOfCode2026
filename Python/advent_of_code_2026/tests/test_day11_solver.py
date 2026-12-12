import pytest

from advent_of_code_2026.day11_solver import (
    AddToAcc,
    Day11Solver,
    LargerAcc,
    NoCondition,
    SmallerAcc,
    SubtractAcc,
)
from advent_of_code_2026.day_solver import DayPart, day_input_text

solver_for_day = Day11Solver()


def input_text() -> str:
    return day_input_text(11)


example_text = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""


def test_parse():
    solver = solver_for_day
    actual = solver.parse(example_text)
    expected = (
        (AddToAcc(48), SmallerAcc(460)),
        (SubtractAcc(1538), NoCondition()),
        (SubtractAcc(2109), LargerAcc(1055)),
        (AddToAcc(513), NoCondition()),
        (AddToAcc(-8), LargerAcc(1554)),
        (SubtractAcc(3937), NoCondition()),
        (SubtractAcc(4773), LargerAcc(2385)),
        (AddToAcc(1), LargerAcc(2380)),
        (SubtractAcc(4765), SmallerAcc(2382)),
        (AddToAcc(-1), SmallerAcc(2384)),
        (SubtractAcc(4769), SmallerAcc(2385)),
        (AddToAcc(-359), NoCondition()),
    )
    assert actual == expected


def test_part1_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part1)
    expected = "3545"
    assert actual == expected


def test_part1_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part1)
    expected = "87339902"
    assert actual == expected


def test_part2_on_example():
    solver = solver_for_day
    actual = solver.solve(example_text, DayPart.Part2)
    expected = "40"
    assert actual == expected


@pytest.mark.parametrize(
    "instruction_count, target",
    [
        (1, 459),
        (1, 460),
        (1, 507),
        (1, 508),
        (2, 1030),
        (2, 1031),
        (2, 1078),
        (2, 1079),
        (3, 1030),
        (3, 1031),
        (3, 1053),
        (3, 1054),
        (3, 1055),
        (3, 1056),
        (4, 1053),
        (4, 1054),
        (4, 1066),
        (4, 1067),
        (4, 1068),
        (4, 1069),
        (5, 1543),
        (5, 1544),
        (5, 1546),
        (5, 1547),
        (5, 1554),
        (5, 1555),
        (5, 1558),
        (5, 1559),
        (5, 1560),
        (5, 1561),
        (6, 2376),
        (6, 2377),
        (6, 2378),
        (6, 2379),
        (6, 2382),
        (6, 2383),
        (6, 2390),
        (6, 2391),
        (6, 2393),
        (6, 2394),
        (7, 2376),
        (7, 2377),
        (7, 2378),
        (7, 2379),
        (7, 2380),
        (7, 2382),
        (7, 2383),
        (7, 2385),
        (7, 2386),
        (7, 2387),
        (7, 2388),
        (8, 2376),
        (8, 2377),
        (8, 2378),
        (8, 2379),
        (8, 2380),
        (8, 2381),
        (8, 2382),
        (8, 2383),
        (8, 2384),
        (8, 2386),
        (8, 2387),
        (8, 2388),
        (8, 2389),
        (9, 2381),
        (9, 2382),
        (9, 2383),
        (9, 2384),
        (9, 2385),
        (9, 2386),
        (9, 2387),
        (9, 2388),
        (9, 2389),
        (10, 2026),
        (11, 2385),
        (12, 2026),
    ],
)
def test_part2_on_example_against_simple(instruction_count: int, target: int):
    solver = solver_for_day
    input = list(solver.parse(example_text))[:instruction_count:]
    actual = str(solver._number_of_preimages(input, target))  # pyright: ignore[reportPrivateUsage]
    expected = solver.solve_part2_simple(input, target)
    assert actual == expected


@pytest.mark.parametrize(
    "instruction_count",
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
)
def test_part2_stages_on_example(instruction_count: int):
    solver = solver_for_day
    full_program = list(solver.parse(example_text))
    preimage = solver._program_preimage([2026], full_program)  # pyright: ignore[reportPrivateUsage]
    shortened_program = full_program[:instruction_count:]
    images_of_preimages = {solver._run_program(p, shortened_program) for p in preimage}  # pyright: ignore[reportPrivateUsage]
    preimage_counts = [
        solver._number_of_preimages(shortened_program, i)  # pyright: ignore[reportPrivateUsage]
        for i in images_of_preimages
    ]
    actual = str(sum(preimage_counts))  # pyright: ignore[reportPrivateUsage]
    expected = "40"
    assert actual == expected


def test_part2_on_real_input():
    solver = solver_for_day
    actual = solver.solve(input_text(), DayPart.Part2)
    expected = "128465305240422"
    assert actual == expected
