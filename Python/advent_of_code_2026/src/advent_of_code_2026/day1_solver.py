from collections import Counter
from functools import reduce
from operator import mul

from .day_solver import DaySolver


class Day1Solver(DaySolver[list[int]]):
    def parse(self, input: str) -> list[int]:
        return [int(s) for s in input.splitlines()]

    def solve_part1(self, input: list[int]) -> str:
        counts = Counter(input)
        ids = [x for (x, _) in counts.most_common(3)]
        result = reduce(mul, ids, 1)
        return str(result)

    def solve_part2(self, input: list[int]) -> str:
        counts = Counter(input)
        ids = [x for (x, _) in counts.most_common()[-3:]]
        result = reduce(mul, ids, 1)
        return str(result)
