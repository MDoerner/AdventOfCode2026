import re
from collections.abc import Iterable
from dataclasses import dataclass
from functools import reduce
from itertools import product

from .day_solver import DaySolver


@dataclass(frozen=True, slots=True)
class Concatenate:
    suffix: int


@dataclass(frozen=True, slots=True)
class Multiply:
    factor: int


@dataclass(frozen=True, slots=True)
class Divide:
    denominator: int


@dataclass(frozen=True, slots=True)
class Replace:
    text: int
    replacement: int


@dataclass(frozen=True, slots=True)
class Octal:
    pass


@dataclass(frozen=True, slots=True)
class Backspace:
    pass


type Button = Concatenate | Multiply | Divide | Replace | Octal | Backspace


class Day5Solver(DaySolver[list[Button]]):
    def _parse_button(self, text: str) -> Button:
        match text:
            case "[oct]":
                return Octal()
            case "[bksp]":
                return Backspace()
            case _ if text.startswith("[/"):
                return Divide(int(text[2:-1:]))
            case _ if text.startswith("[*"):
                return Multiply(int(text[2:-1:]))
            case _ if re.fullmatch(r"\[\d+\]", text):
                return Concatenate(int(text[1:-1:]))
            case _:
                m = re.fullmatch(r"\[(\d+)->(\d+)\]", text)
                if m:
                    return Replace(int(m.group(1)), int(m.group(2)))
                else:
                    raise ValueError

    def parse(self, input: str) -> list[Button]:
        button_line = input.splitlines()[0]
        button_texts = re.findall(r"\[[^\]]+\]", button_line)
        buttons = [self._parse_button(s) for s in button_texts]
        return buttons

    def _push_button(self, display: int, button: Button) -> int:
        match button:
            case Concatenate(suffix):
                return display * 10 + suffix
            case Multiply(factor):
                return display * factor
            case Divide(denominator):
                return display // denominator
            case Replace(text, replacement):
                return int(str(display).replace(str(text), str(replacement)))
            case Octal():
                return int(f"{display:o}")
            case Backspace():
                return display // 10

    def _push_buttons(self, display: int, buttons: Iterable[Button]) -> int:
        return reduce(self._push_button, buttons, display)

    def solve_part1(self, input: list[Button]) -> str:
        three_button_combinations = product(input, repeat=3)
        possible_values = {
            self._push_buttons(0, buttons) for buttons in three_button_combinations
        }
        result = sum(possible_values)
        return str(result)

    def _add_button_push(
        self,
        upper_bound: int,
        buttons: Iterable[Button],
        known_values: set[int],
        boder_values: set[int],
    ) -> tuple[set[int], set[int]]:
        new_known = known_values  # For the algorithm, it is fine to alter the original known_values.
        new_border: set[int] = set()
        for button in buttons:
            for boder_value in boder_values:
                new_value = self._push_button(boder_value, button)
                if new_value < upper_bound and not new_value in new_known:
                    new_known.add(new_value)
                    new_border.add(new_value)
        return (new_known, new_border)

    def _find_all_reachable_values(
        self, start_value: int, upper_bound: int, buttons: list[Button]
    ) -> set[int]:
        known_values = {start_value}
        border_values = {start_value}
        while border_values:
            known_values, border_values = self._add_button_push(
                upper_bound, buttons, known_values, border_values
            )
        return known_values

    # The possible results form a directed graph with button pushes as edges.
    # We just need to perfrom a standard graph exhaustion.
    def solve_part2(self, input: list[Button]) -> str:
        possible_values = self._find_all_reachable_values(
            start_value=0, upper_bound=10000, buttons=input
        )
        result = sum(possible_values)
        return str(result)
