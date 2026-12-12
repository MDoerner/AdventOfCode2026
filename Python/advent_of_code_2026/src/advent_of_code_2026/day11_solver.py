import heapq
import itertools
import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from functools import reduce

from .day_solver import DaySolver


@dataclass(frozen=True, slots=True)
class AddToAcc:
    offset: int


@dataclass(frozen=True, slots=True)
class SubtractAcc:
    base: int


@dataclass(frozen=True, slots=True)
class SmallerAcc:
    bound: int


@dataclass(frozen=True, slots=True)
class LargerAcc:
    bound: int


@dataclass(frozen=True, slots=True)
class NoCondition:
    pass


type Operation = AddToAcc | SubtractAcc
type Condition = SmallerAcc | LargerAcc | NoCondition
type Instruction = tuple[Operation, Condition]
type Program = Iterable[Instruction]


class Day11Solver(DaySolver[Program]):
    def _parse_operation(self, text: str) -> Operation:
        m = re.match(r"acc = acc \+ ([+-]?\d+)", text)
        if m:
            offset = int(m.group(1))
            return AddToAcc(offset)
        m = re.match(r"acc = ([+-]?\d+) - acc", text)
        if m:
            base = int(m.group(1))
            return SubtractAcc(base)
        raise ValueError

    def _parse_condition(self, text: str) -> Condition:
        m = re.search(r"if acc ([<>]) ([+-]?\d+)", text)
        if not m:
            return NoCondition()
        bound = int(m.group(2))
        operator = m.group(1)
        match operator:
            case "<":
                return SmallerAcc(bound)
            case ">":
                return LargerAcc(bound)
            case _:
                raise ValueError

    def _parse_instruction(self, text: str) -> Instruction:
        return (self._parse_operation(text), self._parse_condition(text))

    def parse(self, input: str) -> Program:
        return tuple(self._parse_instruction(line) for line in input.splitlines())

    def _evaluate_operation(self, acc: int, operation: Operation) -> int:
        match operation:
            case AddToAcc(offset):
                return acc + offset
            case SubtractAcc(base):
                return base - acc

    def _evaluate_instruction(self, acc: int, instruction: Instruction) -> int:
        operation, condition = instruction
        match condition:
            case SmallerAcc(bound):
                if acc >= bound:
                    return acc
            case LargerAcc(bound):
                if acc <= bound:
                    return acc
            case NoCondition():
                pass
        return self._evaluate_operation(acc, operation)

    def _run_program(self, initial_acc: int, program: Program) -> int:
        return reduce(self._evaluate_instruction, program, initial_acc)

    def solve_part1(self, input: Program) -> str:
        result = self._run_program(2026, input)
        return str(result)

    def _inverse_operation(self, operation: Operation) -> Operation:
        match operation:
            case AddToAcc(offset):
                return AddToAcc(-offset)
            case SubtractAcc(base):
                return SubtractAcc(base)

    def _instruction_preimage(
        self, target_values: Iterable[int], instruction: Instruction
    ) -> set[int]:
        operation, condition = instruction
        inverse_operation = self._inverse_operation(operation)
        preimages: set[int] = set()
        for target in target_values:
            preimage_if_applied = self._evaluate_operation(target, inverse_operation)
            match condition:
                case NoCondition():
                    preimages.add(preimage_if_applied)
                case SmallerAcc(bound):
                    if preimage_if_applied < bound:
                        preimages.add(preimage_if_applied)
                    if target >= bound:
                        preimages.add(target)
                case LargerAcc(bound):
                    if preimage_if_applied > bound:
                        preimages.add(preimage_if_applied)
                    if target <= bound:
                        preimages.add(target)
        return preimages

    def _program_preimage(
        self, target_values: Iterable[int], program: Program
    ) -> set[int]:
        reversed_program = reversed(list(program))
        return reduce(self._instruction_preimage, reversed_program, target_values)  # pyright: ignore[reportReturnType] The actual return type is that of _instruction_preimage, which is the desired one.

    def _mapped_ranges_with_count(
        self,
        ranges_with_count: Sequence[tuple[None | int, None | int, int]],
        instruction: Instruction,
    ) -> Sequence[tuple[None | int, None | int, int]]:
        operation, condition = instruction
        match condition:
            case NoCondition():
                base_ranges = ranges_with_count
            case SmallerAcc(bound):
                base_ranges = [
                    (start, bound if stop is None or stop >= bound else stop, count)
                    for start, stop, count in ranges_with_count
                    if start is None or start < bound
                ]
            case LargerAcc(bound):
                base_ranges = [
                    (
                        bound + 1 if start is None or start <= bound else start,
                        stop,
                        count,
                    )
                    for start, stop, count in ranges_with_count
                    if stop is None or stop > bound + 1
                ]
        match operation:
            case AddToAcc(_):
                return [
                    (
                        None
                        if start is None
                        else self._evaluate_operation(start, operation),
                        None
                        if stop is None
                        else self._evaluate_operation(stop, operation),
                        count,
                    )
                    for start, stop, count in base_ranges
                ]
            case SubtractAcc(_):
                reversed_result = [
                    (
                        None
                        if stop is None
                        else self._evaluate_operation(stop, operation) + 1,
                        None
                        if start is None
                        else self._evaluate_operation(start, operation) + 1,
                        count,
                    )
                    for start, stop, count in base_ranges
                ]
                return list(reversed(reversed_result))

    def _unmapped_ranges_with_count(
        self,
        ranges_with_count: Sequence[tuple[None | int, None | int, int]],
        instruction: Instruction,
    ) -> Sequence[tuple[None | int, None | int, int]]:
        _operation, condition = instruction
        match condition:
            case NoCondition():
                return []
            case LargerAcc(bound):
                return [
                    (start, bound + 1 if stop is None or stop > bound else stop, count)
                    for start, stop, count in ranges_with_count
                    if start is None or start <= bound
                ]
            case SmallerAcc(bound):
                return [
                    (
                        bound if start is None or start <= bound else start,
                        stop,
                        count,
                    )
                    for start, stop, count in ranges_with_count
                    if stop is None or stop > bound
                ]

    def _overlap_ranges_with_count(
        self,
        a: Sequence[tuple[None | int, None | int, int]],
        b: Sequence[tuple[None | int, None | int, int]],
    ) -> Sequence[tuple[None | int, None | int, int]]:
        if not a:
            return b
        if not b:
            return a
        if a[0][0] is None and a[0][1] is None:
            a_count = a[0][2]
            return [(start, stop, count + a_count) for start, stop, count in b]
        if b[0][0] is None and b[0][1] is None:
            b_count = b[0][2]
            return [(start, stop, count + b_count) for start, stop, count in a]
        a_border_points = [p for range in a for p in range[:2:]]
        b_border_points = [p for range in b for p in range[:2:]]
        unbounded_start = a_border_points[0] is None or b_border_points[0] is None
        unbounded_end = a_border_points[-1] is None or b_border_points[-1] is None
        if a_border_points[0] is None:
            a_border_points = a_border_points[1::]
        if a_border_points[-1] is None:
            a_border_points = a_border_points[:-1:]
        if b_border_points[0] is None:
            b_border_points = b_border_points[1::]
        if b_border_points[-1] is None:
            b_border_points = b_border_points[:-1:]
        border_points: list[int | None] = list(
            heapq.merge(a_border_points, b_border_points)  # pyright: ignore[reportArgumentType, reportUnknownArgumentType] This is fine since we removed all potential None.
        )
        if unbounded_start:
            border_points = [None] + border_points
        if unbounded_end:
            border_points.append(None)
        i = j = 0
        out: list[tuple[None | int, None | int, int]] = []
        for lo, hi in itertools.pairwise(border_points):
            if hi is not None and lo is not None and hi == lo:
                continue
            while (
                i < len(a) and lo is not None and a[i][1] is not None and a[i][1] <= lo  # pyright: ignore[reportOptionalOperand]
            ):
                i += 1
            while (
                j < len(b) and lo is not None and b[j][1] is not None and b[j][1] <= lo  # pyright: ignore[reportOptionalOperand]
            ):
                j += 1
            in_a = i < len(a) and (a[i][0] is None or lo is not None and a[i][0] <= lo)  # pyright: ignore[reportUnknownVariableType, reportOptionalOperand]
            in_b = j < len(b) and (b[j][0] is None or lo is not None and b[j][0] <= lo)  # pyright: ignore[reportUnknownVariableType, reportOptionalOperand]
            if not (in_a or in_b):
                continue
            count = a[i][2] + b[j][2] if in_a and in_b else a[i][2] if in_a else b[j][2]
            if out and out[-1][2] == count and out[-1][1] == lo:
                out[-1] = (out[-1][0], hi, count)  # merge touching same-count segments
            else:
                out.append((lo, hi, count))
        return out

    def _same_number_of_preimages_ranges_after_instruction(
        self,
        same_preimage_count_ranges: Sequence[tuple[None | int, None | int, int]],
        instruction: Instruction,
    ) -> Sequence[tuple[None | int, None | int, int]]:
        unmapped_ranges = self._unmapped_ranges_with_count(
            same_preimage_count_ranges, instruction
        )
        mapped_ranges = self._mapped_ranges_with_count(
            same_preimage_count_ranges, instruction
        )
        result = self._overlap_ranges_with_count(unmapped_ranges, mapped_ranges)
        return result

    def _same_number_of_preimages_ranges_after_program(
        self,
        same_preimage_count_ranges: Sequence[tuple[None | int, None | int, int]],
        program: Program,
    ) -> Sequence[tuple[None | int, None | int, int]]:
        return reduce(
            self._same_number_of_preimages_ranges_after_instruction,
            program,
            same_preimage_count_ranges,
        )

    def _number_of_preimages(self, program: Program, target: int) -> int:
        no_program_preimage_counts = [(None, None, 1)]
        preimage_counts = self._same_number_of_preimages_ranges_after_program(
            no_program_preimage_counts, program
        )
        for start, stop, count in preimage_counts:
            if (start is None or start <= target) and (stop is None or stop > target):
                return count
        return 0

    def solve_part2_simple(self, input: Program, target: int) -> str:
        preimages = self._program_preimage((target,), input)
        result = len(preimages)
        return str(result)

    def solve_part2(self, input: Program) -> str:
        # preimages = self._program_preimage((2026,), input)
        # result = len(preimages)
        result = self._number_of_preimages(input, 2026)
        return str(result)
