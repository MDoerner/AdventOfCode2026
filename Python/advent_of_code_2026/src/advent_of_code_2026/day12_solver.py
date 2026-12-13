import heapq
import re
from enum import IntEnum
from itertools import groupby
from operator import itemgetter

from .day_solver import DaySolver

type RoomId = str
type MundaneRoom = list[list[bool]]
type RecursiveRoom = list[list[RoomId]]
type Room = tuple[RoomId, RecursiveRoom, MundaneRoom]
type Workshop = dict[RoomId, Room]


class Direction(IntEnum):
    Up = 0
    Left = 1
    Down = 2
    Right = 4


type Coordinate = int
type Point = tuple[Coordinate, Coordinate]
type RecursiveCoordinate = tuple[int, ...]
type Opening = tuple[Direction, RecursiveCoordinate]
type Distance = int
type RecursionLevel = int
type RoomPathProperties = tuple[
    dict[Direction, list[Opening]], dict[Opening, list[tuple[Opening, Distance]]]
]


class Day12Solver(DaySolver[Workshop]):
    def _parse_mundane_room(self, text: str) -> MundaneRoom:
        return [[c == "." for c in line] for line in text.splitlines()]

    def _parse_recursive_room(self, text: str) -> RecursiveRoom:
        return [[c for c in line] for line in text.splitlines()]

    def _parse_room_id(self, text: str) -> RoomId:
        m = re.match(r'Room "(.)":', text)
        if not m:
            raise ValueError
        return m.group(1)

    def _parse_room(self, text: str) -> Room:
        parts = text.split("\n\n")
        room_id = self._parse_room_id(parts[0])
        recursive_room = self._parse_recursive_room(parts[1])
        mundane_room = self._parse_mundane_room(parts[2])
        return (room_id, recursive_room, mundane_room)

    def parse(self, input: str) -> Workshop:
        room_specs = input.split("\n\n\n")
        rooms = (self._parse_room(spec) for spec in room_specs)
        return {room[0]: room for room in rooms}

    def _on_border(self, width: int, height: int, point: Point) -> bool:
        x, y = point
        return x == 0 or x == width - 1 or y == 0 or y == height - 1

    def _in_room(self, width: int, height: int, point: Point) -> bool:
        x, y = point
        return x >= 0 and x < width and y >= 0 and y < height

    def _border_directions(
        self, width: int, height: int, point: Point
    ) -> list[Direction]:
        out: list[Direction] = []
        x, y = point
        if x == 0:
            out.append(Direction.Left)
        if y == 0:
            out.append(Direction.Up)
        if x == width - 1:
            out.append(Direction.Right)
        if y == height - 1:
            out.append(Direction.Down)
        return out

    def _mundane_opening_specs(
        self, width: int, height: int, point: Point
    ) -> list[Opening]:
        out: list[Opening] = []
        x, y = point
        if x == 0:
            out.append((Direction.Left, (y,)))
        if y == 0:
            out.append((Direction.Up, (x,)))
        if x == width - 1:
            out.append((Direction.Right, (y,)))
        if y == height - 1:
            out.append((Direction.Down, (x,)))
        return out

    def _recursed_opening_spec(self, point: Point, opening: Opening) -> Opening:
        x, y = point
        direction, level = opening
        match direction:
            case Direction.Left | Direction.Right:
                return (direction, (y, *level))
            case Direction.Up | Direction.Down:
                return (direction, (x, *level))

    def _border_point(self, width: int, height: int, opening: Opening) -> Point:
        direction, level = opening
        match direction:
            case Direction.Left:
                return (0, level[0])
            case Direction.Right:
                return (width - 1, level[0])
            case Direction.Up:
                return (level[0], 0)
            case Direction.Down:
                return (level[0], height - 1)

    def _neighbours(self, position: Point) -> tuple[Point, Point, Point, Point]:
        x, y = position
        return ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))

    def _is_passable(self, room: MundaneRoom, position: Point) -> bool:
        x, y = position
        return room[y][x]

    def _shortest_paths_to_mundane_border(
        self, room: MundaneRoom, start_opening: Opening
    ) -> list[tuple[Opening, Distance]]:
        height = len(room)
        width = len(room[0])
        start = self._border_point(width, height, start_opening)
        border_distances: list[tuple[Opening, Distance]] = []
        visited = {start}
        border = {start}
        distance = 0
        while border:
            new_border: set[Point] = set()
            for candidate in border:
                if (
                    self._on_border(width, height, candidate)
                    and not candidate in visited
                ):
                    opening_specs = self._mundane_opening_specs(
                        width, height, candidate
                    )
                    border_distances = border_distances + [
                        (opening, distance) for opening in opening_specs
                    ]
                visited.add(candidate)
                new_neighbours = (
                    nb
                    for nb in self._neighbours(candidate)
                    if not nb in visited
                    and not nb in border
                    and self._in_room(width, height, nb)
                    and self._is_passable(room, nb)
                )
                new_border = new_border.union(new_neighbours)
            distance += 1
            border = new_border
        return border_distances

    def _mundane_room_path_properties(
        self, mundane_room: MundaneRoom
    ) -> RoomPathProperties:
        potential_left_openings = [
            (Direction.Left, (y,)) for y, row in enumerate(mundane_room) if row[0]
        ]
        potential_right_openings = [
            (Direction.Right, (y,)) for y, row in enumerate(mundane_room) if row[-1]
        ]
        potential_up_openings = [
            (Direction.Up, (x,))
            for x, passable in enumerate(mundane_room[0])
            if passable
        ]
        potential_down_openings = [
            (Direction.Down, (x,))
            for x, passable in enumerate(mundane_room[-1])
            if passable
        ]
        potential_openings = (
            potential_left_openings
            + potential_right_openings
            + potential_up_openings
            + potential_down_openings
        )
        border_distances = {
            opening: self._shortest_paths_to_mundane_border(mundane_room, opening)
            for opening in potential_openings
        }
        border_distances = {
            opening: distances
            for opening, distances in border_distances.items()
            if distances
        }
        non_deadend_openings = {
            direction: list(openings)
            for direction, openings in groupby(
                sorted(border_distances.keys()), key=itemgetter(0)
            )
        }
        return (non_deadend_openings, border_distances)

    def _sub_opening(self, opening: Opening) -> Opening:
        direction, recursive_level = opening
        sub_level = recursive_level[1::]
        return (direction, sub_level)

    def _room_type(self, room: RecursiveRoom, position: Point) -> RoomId:
        x, y = position
        return room[y][x]

    def _mirror_opening(self, opening: Opening) -> Opening:
        direction, level = opening
        match direction:
            case Direction.Left:
                return (Direction.Right, level)
            case Direction.Right:
                return (Direction.Left, level)
            case Direction.Up:
                return (Direction.Down, level)
            case Direction.Down:
                return (Direction.Up, level)

    def _neighbour_in_direction(self, point: Point, direction: Direction) -> Point:
        x, y = point
        match direction:
            case Direction.Left:
                return (x - 1, y)
            case Direction.Right:
                return (x + 1, y)
            case Direction.Up:
                return (x, y - 1)
            case Direction.Down:
                return (x, y + 1)

    def _shortest_paths_to_recursive_border(
        self,
        contained_properties: dict[RoomId, RoomPathProperties],
        room: RecursiveRoom,
        start_opening: Opening,
    ) -> list[tuple[Opening, Distance]]:
        height = len(room)
        width = len(room[0])
        start_point = self._border_point(width, height, start_opening)
        start_subopening = self._sub_opening(start_opening)
        border_distances: list[tuple[Opening, Distance]] = []
        visited = {(start_point, start_subopening)}
        start_room_type = self._room_type(room, start_point)
        _, start_distances = contained_properties[start_room_type]
        processing_queue = [
            (distance, start_point, other_opening)
            for other_opening, distance in start_distances[start_subopening]
        ]
        heapq.heapify(processing_queue)
        while processing_queue:
            distance, candidate_point, candidate_subopening = heapq.heappop(
                processing_queue
            )
            if (candidate_point, candidate_subopening) in visited:
                continue  # We have seen a shorter path already.
            visited.add((candidate_point, candidate_subopening))
            if self._on_border(width, height, candidate_point) and candidate_subopening[
                0
            ] in self._border_directions(width, height, candidate_point):
                opening = self._recursed_opening_spec(
                    candidate_point, candidate_subopening
                )
                border_distances.append((opening, distance))
                continue  # There is nothin on the other side, so no more neighbours from here.

            neighbour_point = self._neighbour_in_direction(
                candidate_point, candidate_subopening[0]
            )
            if not self._in_room(width, height, neighbour_point):
                continue  # Just for safety; this should never happen.
            neighbour_room_type = self._room_type(room, neighbour_point)
            _, neighbour_border_distances = contained_properties[neighbour_room_type]
            neighbour_opening = self._mirror_opening(candidate_subopening)
            if not neighbour_opening in neighbour_border_distances:
                continue  # The other side is blocked or a dead-end.
            visited.add((neighbour_point, neighbour_opening))
            for (
                other_neighbour_opening,
                in_neighbour_distance,
            ) in neighbour_border_distances[neighbour_opening]:
                heapq.heappush(
                    processing_queue,
                    (
                        distance
                        + in_neighbour_distance
                        + 1,  # +1 for stepping into the neighbour
                        neighbour_point,
                        other_neighbour_opening,
                    ),
                )
        return border_distances

    def _recursive_room_path_properties_impl(
        self,
        workshop: Workshop,
        room_id: RoomId,
        recursion_level: int,
        known_properties: dict[tuple[RoomId, RecursionLevel], RoomPathProperties],
    ) -> RoomPathProperties:
        if (room_id, recursion_level) in known_properties:
            return known_properties[(room_id, recursion_level)]
        room_spec = workshop[room_id]
        if recursion_level == 0:
            _, _, mundane_room = room_spec
            properties = self._mundane_room_path_properties(mundane_room)
            known_properties[(room_id, recursion_level)] = properties
            return properties
        _, recursive_room, _ = room_spec

        contained_room_types = {
            room_type for row in recursive_room for room_type in row
        }
        contained_room_properties = {
            room_type: self._recursive_room_path_properties_impl(
                workshop, room_type, recursion_level - 1, known_properties
            )
            for room_type in contained_room_types
        }

        potential_left_openings = [
            (Direction.Left, (y, *level))
            for y, row in enumerate(recursive_room)
            for _, level in contained_room_properties[row[0]][0].get(Direction.Left, [])
        ]
        potential_right_openings = [
            (Direction.Right, (y, *level))
            for y, row in enumerate(recursive_room)
            for _, level in contained_room_properties[row[-1]][0].get(
                Direction.Right, []
            )
        ]
        potential_up_openings = [
            (Direction.Up, (x, *level))
            for x, room_type in enumerate(recursive_room[0])
            for _, level in contained_room_properties[room_type][0].get(
                Direction.Up, []
            )
        ]
        potential_down_openings = [
            (Direction.Down, (x, *level))
            for x, room_type in enumerate(recursive_room[-1])
            for _, level in contained_room_properties[room_type][0].get(
                Direction.Down, []
            )
        ]
        potential_openings = (
            potential_left_openings
            + potential_right_openings
            + potential_up_openings
            + potential_down_openings
        )

        border_distances = {
            opening: self._shortest_paths_to_recursive_border(
                contained_room_properties, recursive_room, opening
            )
            for opening in potential_openings
        }
        border_distances = {
            opening: distances
            for opening, distances in border_distances.items()
            if distances
        }
        non_deadend_openings = {
            direction: list(openings)
            for direction, openings in groupby(
                sorted(border_distances.keys()), key=itemgetter(0)
            )
        }
        properties = (non_deadend_openings, border_distances)
        known_properties[(room_id, recursion_level)] = properties
        return properties

    def _recursive_room_path_properties(
        self, workshop: Workshop, room_id: RoomId, recursion_level: RecursionLevel
    ) -> RoomPathProperties:
        return self._recursive_room_path_properties_impl(
            workshop, room_id, recursion_level, {}
        )

    def _shortest_path_length(
        self,
        room_properties: RoomPathProperties,
        start_direction: Direction,
        end_direction: Direction,
    ) -> int | None:
        openings, distances = room_properties
        if not start_direction in openings:
            return None
        start_points = openings[start_direction]
        relevant_distances = [
            distance
            for start in start_points
            for (direction, _level), distance in distances[start]
            if direction == end_direction
        ]
        if not relevant_distances:
            return None
        return min(relevant_distances)

    def solve_part1(self, input: Workshop) -> str:
        properties = self._recursive_room_path_properties(input, "T", 9)
        result = self._shortest_path_length(properties, Direction.Left, Direction.Right)
        if not result:
            return "No path!"
        return str(result)

    def solve_part2(self, input: Workshop) -> str:
        raise NotImplementedError
