import math
import re
from dataclasses import dataclass

from .day_solver import DaySolver


@dataclass(frozen=True, slots=True)
class PasswordParameters:
    seed: str
    start: int
    length: int


class Day8Solver(DaySolver[PasswordParameters]):
    def _parse_seed(self, text: str) -> str:
        m = re.fullmatch(r"Seed:\s+(\S+)", text)
        if not m:
            raise ValueError
        return m.group(1)

    def _parse_start(self, text: str) -> int:
        m = re.fullmatch(r"Password start:\s+(\d+)", text)
        if not m:
            raise ValueError
        return int(m.group(1))

    def _parse_length(self, text: str) -> int:
        m = re.fullmatch(r"Password length:\s+(\d+)", text)
        if not m:
            raise ValueError
        return int(m.group(1))

    def parse(self, input: str) -> PasswordParameters:
        lines = input.splitlines()
        seed = self._parse_seed(lines[0])
        start = self._parse_start(lines[1])
        length = self._parse_length(lines[2])
        return PasswordParameters(seed, start, length)

    def _char_at_position(
        self, seed_length: int, known: dict[int, str], pos: int
    ) -> str:
        if pos - 1 in known:
            return known[pos - 1]
        x = pos - seed_length
        n = math.ceil(0.5 * (-1 + math.sqrt(8 * x + 1)))
        upper_extension_bound = (n * (n + 1)) // 2
        reference_position = n + (upper_extension_bound - x)
        result = self._char_at_position(seed_length, known, reference_position)
        known[pos - 1] = result
        return result

    def _password_from_parameters(self, params: PasswordParameters) -> str:
        relevant_positions = range(params.start, params.start + params.length)
        known = {i: c for i, c in enumerate(params.seed)}
        seed_length = len(params.seed)
        chars = [
            self._char_at_position(seed_length, known, pos)
            for pos in relevant_positions
        ]
        return "".join(chars)

    def solve_part1(self, input: PasswordParameters) -> str:
        return self._password_from_parameters(input)

    def solve_part2(self, input: PasswordParameters) -> str:
        offset = 100000000000000
        adjusted_parameters = PasswordParameters(
            input.seed, input.start + offset, input.length
        )
        return self._password_from_parameters(adjusted_parameters)
