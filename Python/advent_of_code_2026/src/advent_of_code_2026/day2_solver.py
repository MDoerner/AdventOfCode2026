from array import array
from collections.abc import Callable
from enum import Enum
from functools import reduce
from itertools import pairwise

from .day_solver import DaySolver


class WaypointType(Enum):
    Red = 0
    Orange = 1
    Yellow = 2
    Green = 3
    Blue = 4
    Violet = 5


class Day2Solver(DaySolver[list[WaypointType]]):
    def _parse_waypoint(self, c: str) -> WaypointType:
        match c:
            case "r":
                return WaypointType.Red
            case "o":
                return WaypointType.Orange
            case "y":
                return WaypointType.Yellow
            case "g":
                return WaypointType.Green
            case "b":
                return WaypointType.Blue
            case "v":
                return WaypointType.Violet
            case _:
                raise ValueError

    def parse(self, input: str) -> list[WaypointType]:
        return [self._parse_waypoint(c) for c in input.splitlines()[0]]

    def _distance_to_next_fnc(
        self,
        sequence: list[WaypointType],
    ) -> Callable[[int, WaypointType], int]:
        def distance_to_next_dyn(pos: int, target: WaypointType) -> int:
            try:
                new_pos = sequence.index(target, pos + 1)
                return new_pos - pos
            except ValueError:
                pass
            try:
                new_pos = sequence.index(target, 0, pos + 1)
                return new_pos + len(sequence) - pos
            except ValueError:
                return 0

        def distance_index(pos: int, target: WaypointType) -> int:
            return pos * len(WaypointType) + int(target.value)

        distances = array(
            "i",
            (
                distance_to_next_dyn(pos, target)
                for pos in range(len(sequence))
                for target in WaypointType
            ),
        )

        def distance_to_next(pos: int, target: WaypointType) -> int:
            return distances[distance_index(pos, target)]

        return distance_to_next

    def _target_position_fnc(
        self, sequence: list[WaypointType]
    ) -> Callable[[int, int], int]:
        seq_len = len(sequence)

        def target_pos(pos: int, distance: int) -> int:
            return (pos + distance) % seq_len

        return target_pos

    def _move_to_target_fnc(
        self,
        distance_fnc: Callable[[int, WaypointType], int],
        target_pos_fnc: Callable[[int, int], int],
    ) -> Callable[[int, int, WaypointType], tuple[int, int]]:
        def move_to_target(
            pos: int, dist: int, target: WaypointType
        ) -> tuple[int, int]:
            added_dist = distance_fnc(pos, target)
            new_pos = target_pos_fnc(pos, added_dist)
            return (new_pos, dist + added_dist)

        return move_to_target

    def solve_part1(self, input: list[WaypointType]) -> str:
        sequence = self.parse("roygbv")
        dist_fnc = self._distance_to_next_fnc(sequence)
        target_pos_fnc = self._target_position_fnc(sequence)
        move_to_target_fnc = self._move_to_target_fnc(dist_fnc, target_pos_fnc)
        start_pos = 0
        (_end_pos, total_distance) = reduce(
            lambda state, target: move_to_target_fnc(state[0], state[1], target),
            input,
            (start_pos, 0),
        )
        return str(total_distance)

    def solve_part2(self, input: list[WaypointType]) -> str:
        start_waypoint = WaypointType.Red
        number_of_waypoints = len(WaypointType)
        present_types = set(input)
        round_trip_distances = number_of_waypoints * (len(input) - len(present_types))
        if start_waypoint in present_types:
            round_trip_distances = round_trip_distances + number_of_waypoints
            if len(present_types) == 1:
                return str(round_trip_distances)
        present_types_in_order = sorted(
            (w for w in present_types if w != start_waypoint),
            key=lambda w: (w.value - start_waypoint.value) % number_of_waypoints,
            reverse=True,
        )
        first_change_distance = (
            present_types_in_order[0].value - start_waypoint.value
        ) % number_of_waypoints
        change_distances = first_change_distance + sum(
            number_of_waypoints - (s.value - t.value) % number_of_waypoints
            for (s, t) in pairwise(present_types_in_order)
        )
        total_distance = round_trip_distances + change_distances
        return str(total_distance)
