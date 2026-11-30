from abc import ABC, abstractmethod
from enum import Enum

from .paths import DAY_INPUTS_DIR


class DayPart(Enum):
    Part1 = 1
    Part2 = 2


def day_input_text(day: int) -> str:
    path = DAY_INPUTS_DIR / f"Day{day}.txt"
    text = path.read_text(encoding="utf-8")
    return text


class DaySolver[T](ABC):
    @abstractmethod
    def parse(self, input: str) -> T:
        raise NotImplementedError

    @abstractmethod
    def solve_part1(self, input: T) -> str:
        raise NotImplementedError

    @abstractmethod
    def solve_part2(self, input: T) -> str:
        raise NotImplementedError

    def solve(self, input_text: str, part: DayPart) -> str:
        input = self.parse(input_text)
        match part:
            case DayPart.Part1:
                return self.solve_part1(input)
            case DayPart.Part2:
                return self.solve_part2(input)
            case _:
                raise ValueError
