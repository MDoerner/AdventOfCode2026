import heapq
from functools import reduce
from operator import mul

from .day_solver import DaySolver

type Terrain = list[list[bool]]
type Coordinate = int
type Point = tuple[Coordinate, Coordinate]
type ShelterPosition = Point
type RobotPosition = Point
type Group = tuple[RobotPosition, ...]
type Region = tuple[set[ShelterPosition], Terrain]
type RegionState = tuple[tuple[RobotPosition, ...], Region]


class Day10Solver(DaySolver[tuple[RegionState, ...]]):
    def _parse_region(self, text: str) -> RegionState:
        terrain = [[c != "#" for c in line] for line in text.splitlines()]
        robots: set[RobotPosition] = set()
        shelters: set[ShelterPosition] = set()
        for y, line in enumerate(text.splitlines()):
            for x, c in enumerate(line):
                match c:
                    case "S":
                        shelters.add((x, y))
                    case "@":
                        robots.add((x, y))
                    case _:
                        pass
        return (tuple(sorted(robots)), (shelters, terrain))

    def parse(self, input: str) -> tuple[RegionState, ...]:
        reqion_texts = input.split("\n\n")
        return tuple(self._parse_region(region_text) for region_text in reqion_texts)

    def _neighbours(
        self, position: RobotPosition
    ) -> tuple[RobotPosition, RobotPosition, RobotPosition, RobotPosition]:
        x, y = position
        return ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))

    def _is_passable(self, terrain: Terrain, position: RobotPosition) -> bool:
        x, y = position
        return terrain[y][x]

    def _shortest_path_one_robot(
        self, region: Region, start: RobotPosition
    ) -> int | None:
        shelters, terrain = region
        visited = {start}
        border = {start}
        distance = 0
        while border:
            new_border: set[RobotPosition] = set()
            for candidate in border:
                if candidate in shelters:
                    return distance
                visited.add(candidate)
                new_neighbours = (
                    nb
                    for nb in self._neighbours(candidate)
                    if not nb in visited
                    and not nb in border
                    and self._is_passable(terrain, nb)
                )
                new_border = new_border.union(new_neighbours)
            distance += 1
            border = new_border
        return None

    def _shortest_individual_paths(self, start_state: RegionState) -> int | None:
        starts, region = start_state
        shortest_path_lengths = tuple(
            self._shortest_path_one_robot(region, start) for start in starts
        )
        if any(result is None for result in shortest_path_lengths):
            return None
        return sum(shortest_path_lengths)  # pyright: ignore[reportCallIssue, reportArgumentType, reportUnknownVariableType] This is fine after the check above.

    def solve_part1(self, input: tuple[RegionState, ...]) -> str:
        region_results = [self._shortest_individual_paths(start) for start in input]
        if any(result is None for result in region_results):
            return "No such path!"
        result = reduce(mul, region_results, 1)  # pyright: ignore[reportArgumentType] The check above takes care of the None variants.
        return str(result)

    def _broadcast_neighbours(
        self, terrain: Terrain, group: Group
    ) -> tuple[Group, ...]:
        neighbours_by_robot = [self._neighbours(pos) for pos in group]
        potential_neighbours = zip(*neighbours_by_robot)
        actual_neighbours = tuple(
            tuple(
                nb_pos if self._is_passable(terrain, nb_pos) else pos
                for nb_pos, pos in zip(nb, group)
            )
            for nb in potential_neighbours
        )
        return actual_neighbours

    def _distance_next_right_shelters(
        self, shelters: set[ShelterPosition], position: RobotPosition
    ) -> int:
        x, y = position
        right_shelters = ((s, t) for s, t in shelters if s >= x)
        distances = (abs(s - x) + abs(t - y) for s, t in right_shelters)
        return min(distances)

    def _distance_to_shelters(
        self, shelters: set[ShelterPosition], group: Group
    ) -> int:
        return max(
            self._distance_next_right_shelters(shelters, robot) for robot in group
        )

    def _shortest_path_broadcast(
        self, region: Region, starts: tuple[RobotPosition, ...]
    ) -> int | None:
        shelters, terrain = region
        found = {starts}
        processing_queue = [
            (2 * 0 + self._distance_to_shelters(shelters, starts), 0, starts)
        ]
        while processing_queue:
            _, distance, candidate = heapq.heappop(processing_queue)
            if all(robot in shelters for robot in candidate):
                return distance
            new_neighbours = (
                nb
                for nb in self._broadcast_neighbours(terrain, candidate)
                if not nb in found
            )
            next_distance = distance + 1
            for neighbour in new_neighbours:
                found.add(neighbour)
                heapq.heappush(
                    processing_queue,
                    (
                        next_distance + self._distance_to_shelters(shelters, neighbour),
                        next_distance,
                        neighbour,
                    ),
                )
        return None

    def _shortest_broadcast_paths(self, start_state: RegionState) -> int | None:
        starts, region = start_state
        shortest_path = self._shortest_path_broadcast(region, starts)
        return shortest_path

    def solve_part2(self, input: tuple[RegionState, ...]) -> str:
        region_results = [self._shortest_broadcast_paths(start) for start in input]
        if any(result is None for result in region_results):
            return "No such path!"
        result = reduce(mul, region_results, 1)  # pyright: ignore[reportArgumentType] The check above takes care of the None variants.
        return str(result)
