import re
from collections.abc import Iterable
from dataclasses import dataclass
from itertools import chain, groupby
from operator import itemgetter

import numpy as np
import scipy.linalg as la  # pyright: ignore[reportMissingTypeStubs]
from sympy import Matrix

from .day_solver import DaySolver

type Tag = str
type Coordinate = int
type Point = tuple[Coordinate, Coordinate]


@dataclass(frozen=True, slots=True)
class Location:
    location: Point


@dataclass(frozen=True, slots=True)
class Offset:
    base: Tag
    offset: Point


@dataclass(frozen=True, slots=True)
class Middle:
    base: Tag
    target: Tag


@dataclass(frozen=True, slots=True)
class DoubleOffset:
    base: Tag
    target: Tag


type LocationSpec = Location | Offset | Middle | DoubleOffset
type TaggedSpec = tuple[Tag, LocationSpec]
type LocationInstructions = dict[Tag, tuple[LocationSpec, ...]]


class Day7Solver(DaySolver[tuple[TaggedSpec, ...]]):
    def _parse_location(self, text: str) -> tuple[Tag, Location] | None:
        m = re.fullmatch(r"(\S+)\s+is\s+at\s+([+-]?\d+),([+-]?\d+)", text)
        if not m:
            return None
        tag = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        spec = Location((x, y))
        return (tag, spec)

    def _parse_offset(self, text: str) -> tuple[Tag, Offset] | None:
        m = re.fullmatch(r"(\S+)\s+is\s+([+-]?\d+),([+-]?\d+)\s+from\s+(\S+)", text)
        if not m:
            return None
        tag = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        base = m.group(4)
        spec = Offset(base, (x, y))
        return (tag, spec)

    def _parse_middle(self, text: str) -> tuple[Tag, Middle] | None:
        m = re.fullmatch(r"(\S+)\s+is\s+between\s+(\S+)\s+and\s+(\S+)", text)
        if not m:
            return None
        tag = m.group(1)
        base = m.group(2)
        target = m.group(3)
        middle_spec = Middle(base, target)
        return (tag, middle_spec)

    def _parse_tagged_location_spec(self, text: str) -> tuple[Tag, LocationSpec]:
        for parser in (self._parse_location, self._parse_offset, self._parse_middle):
            spec = parser(text)
            if spec:
                return spec
        raise ValueError

    def _rule_priority(self, spec: LocationSpec) -> int:
        match spec:
            case Location(_):
                return 1
            case Offset(_, _):
                return 2
            case Middle(_, _):
                return 3
            case DoubleOffset(_, _):
                return 4

    def _complete_spec(self, tagged_spec: TaggedSpec) -> tuple[TaggedSpec, ...]:
        tag, spec = tagged_spec
        match spec:
            case Location(_):
                return (tagged_spec,)
            case Offset(base, (x, y)):
                return (tagged_spec, (base, Offset(tag, (-x, -y))))
            case Middle(base, target):
                return (
                    tagged_spec,
                    (target, DoubleOffset(base, tag)),
                    (base, DoubleOffset(target, tag)),
                )
            case DoubleOffset(base, target):
                return (
                    tagged_spec,
                    (target, Middle(base, tag)),
                    (base, DoubleOffset(tag, target)),
                )

    def _complete_specs(self, tagged_specs: Iterable[TaggedSpec]) -> list[TaggedSpec]:
        return list(
            chain.from_iterable(
                self._complete_spec(tagged_spec) for tagged_spec in tagged_specs
            )
        )

    def _complete_and_condense_specs(
        self, tagged_specs: Iterable[TaggedSpec]
    ) -> LocationInstructions:
        completed_tagged_specs = self._complete_specs(tagged_specs)
        sorted_specs = sorted(completed_tagged_specs, key=itemgetter(0))
        specs_by_tag = {
            tag: tuple(sorted((spec for _, spec in group), key=self._rule_priority))
            for tag, group in groupby(sorted_specs, key=itemgetter(0))
        }
        return specs_by_tag

    def parse(self, input: str) -> tuple[TaggedSpec, ...]:
        tagged_specs = tuple(
            self._parse_tagged_location_spec(line) for line in input.splitlines()
        )
        return tagged_specs

    def _evaluate_spec(
        self,
        specs: LocationInstructions,
        known: dict[Tag, Point],
        open: set[Tag],
        spec: LocationSpec,
    ) -> Point | None:
        match spec:
            case Location(p):
                return p
            case Offset(base_tag, (x, y)):
                maybe_base = self._evaluate_location_impl(specs, base_tag, known, open)
                if not maybe_base:
                    return None
                a, b = maybe_base
                return (a + x, b + y)
            case Middle(base_tag, target_tag):
                maybe_base = self._evaluate_location_impl(specs, base_tag, known, open)
                maybe_target = self._evaluate_location_impl(
                    specs, target_tag, known, open
                )
                if not maybe_base or not maybe_target:
                    return None
                x, y = maybe_base
                a, b = maybe_target
                return ((x + a) // 2, (y + b) // 2)
            case DoubleOffset(base_tag, target_tag):
                maybe_base = self._evaluate_location_impl(specs, base_tag, known, open)
                if not maybe_base:
                    return None
                maybe_target = self._evaluate_location_impl(
                    specs, target_tag, known, open
                )
                if not maybe_target:
                    return None
                x, y = maybe_base
                a, b = maybe_target
                return (2 * a - x, 2 * b - y)

    def _evaluate_location_impl(
        self,
        specs: LocationInstructions,
        tag: Tag,
        known: dict[Tag, Point],
        visited: set[Tag],
    ) -> Point | None:
        if tag in known:
            return known[tag]
        if tag in visited:  # this is an unsolved circle
            return None
        if not tag in specs:  # reference to non-existing tag
            return None
        visited.add(tag)
        tag_specs = specs[tag]
        for spec in tag_specs:
            maybe_result = self._evaluate_spec(specs, known, visited, spec)
            if maybe_result:
                known[tag] = maybe_result
                return maybe_result
        return None

    def _evaluate_location(self, specs: LocationInstructions, tag: Tag) -> Point | None:
        return self._evaluate_location_impl(specs, tag, known={}, visited=set())

    def _solve_via_evaluation(
        self, tagged_specs: tuple[TaggedSpec, ...], target: Tag
    ) -> Point | None:
        specs_by_tag = self._complete_and_condense_specs(tagged_specs)
        return self._evaluate_location(specs_by_tag, target)

    def solve_part1(self, input: tuple[TaggedSpec, ...]) -> str:
        maybe_result = self._solve_via_evaluation(input, "SHOVEL")
        if not maybe_result:
            return "SHOVEL not found!"
        x, y = maybe_result
        return f"{x},{y}"

    def _build_equation(
        self, tags: tuple[Tag, ...], tagged_spec: TaggedSpec
    ) -> tuple[list[Coordinate], Point]:
        tag, spec = tagged_spec
        match spec:
            case Location(p):
                return ([1 if t == tag else 0 for t in tags], p)
            case Offset(base, offset):
                return (
                    [1 if t == tag else -1 if t == base else 0 for t in tags],
                    offset,
                )
            case Middle(base, target):
                return (
                    [
                        2 if t == tag else -1 if t == base or t == target else 0
                        for t in tags
                    ],
                    (0, 0),
                )
            case DoubleOffset(base, target):
                return (
                    [
                        2 if t == target else -1 if t == base or t == tag else 0
                        for t in tags
                    ],
                    (0, 0),
                )

    def _evaluate_via_equations(
        self, tags: tuple[Tag, ...], tagged_specs: Iterable[TaggedSpec], target: Tag
    ) -> Point | None:
        if not target in tags:
            return None
        equations = [
            self._build_equation(tags, tagged_spec) for tagged_spec in tagged_specs
        ]
        A = Matrix([coeffs for coeffs, _ in equations])
        bx = Matrix([x for _, (x, _) in equations])
        by = Matrix([y for _, (_, y) in equations])
        solx, _paramsx = A.gauss_jordan_solve(bx)  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]
        soly, _paramsy = A.gauss_jordan_solve(by)  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]

        A_ = np.asarray([coeffs for coeffs, _ in equations], dtype=float)
        bx_ = np.asarray([x for _, (x, _) in equations], dtype=float)
        by_ = np.asarray([y for _, (_, y) in equations], dtype=float)
        rx, *_ = la.lstsq(A_, bx_)  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]
        ry, *_ = la.lstsq(A_, by_)  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]

        target_index = tags.index(target)
        # return (round(rx[target_index]), round(ry[target_index]))  # pyright: ignore[reportUnknownVariableType, reportUnknownArgumentType]
        return (solx[target_index], soly[target_index])  # pyright: ignore[reportUnknownVariableType, reportUnknownArgumentType]

    def _solve_via_equations(
        self, tagged_specs: tuple[TaggedSpec, ...], target: Tag
    ) -> Point | None:
        specs_by_tag = self._complete_and_condense_specs(tagged_specs)
        visited: set[Tag] = set()
        _ = self._evaluate_location_impl(specs_by_tag, target, {}, visited)
        relevant_tags = tuple(visited)
        relevant_specs = (
            (tag, spec)
            for tag, spec in self._complete_specs(tagged_specs)
            if tag in relevant_tags
        )
        return self._evaluate_via_equations(relevant_tags, relevant_specs, target)

    def solve_part2(self, input: tuple[TaggedSpec, ...]) -> str:
        maybe_result = self._solve_via_equations(input, "X")
        if maybe_result:
            x, y = maybe_result
            return f"{x},{y}"
        return "X not found!"
