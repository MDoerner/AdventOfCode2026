import copy
import heapq
from enum import IntEnum

from .day_solver import DaySolver


class Trace(IntEnum):
    Damaged = 0
    Vertical = 1
    Horizontal = 2
    RightDown = 3
    LeftDown = 4
    RightUp = 5
    LeftUp = 6
    Obstruction = 7


# using a NumPy array would be more efficient, but let's keep it simple.
type Board = list[list[Trace]]
type Coordinate = int
type Point = tuple[Coordinate, Coordinate]
type PriorityQueue = list[tuple[int, Point]]


class Day9Solver(DaySolver[Board]):
    def _parse_trace(self, c: str) -> Trace:
        match c:
            case "#":
                return Trace.Obstruction
            case ".":
                return Trace.Damaged
            case "|":
                return Trace.Vertical
            case "-":
                return Trace.Horizontal
            case "F":
                return Trace.RightDown
            case "7":
                return Trace.LeftDown
            case "L":
                return Trace.RightUp
            case "J":
                return Trace.LeftUp
            case _:
                raise ValueError

    def parse(self, input: str) -> Board:
        return [[self._parse_trace(c) for c in line] for line in input.splitlines()]

    trace_base_costs = (0, 2, 3, 5, 7, 11, 13, 0)

    def _trace_base_cost(self, trace: Trace) -> int:
        return self.trace_base_costs[trace]

    def _trace_cost(self, trace: Trace, position: Point) -> int:
        x, y = position
        position_factor = 1 + y + 1000 * x
        return self._trace_base_cost(trace) * position_factor

    def _board_cost(self, board: Board) -> int:
        trace_costs = (
            self._trace_cost(trace, (x, y))
            for y, row in enumerate(board)
            for x, trace in enumerate(row)
        )
        return sum(trace_costs)

    def _trace_possible(
        self,
        trace: Trace,
        left_open: bool,
        right_open: bool,
        up_open: bool,
        down_open: bool,
        left_required: bool,
        right_required: bool,
        up_required: bool,
        down_required: bool,
    ) -> bool:
        match trace:
            case Trace.Vertical:
                return (
                    up_open and down_open and not left_required and not right_required
                )
            case Trace.Horizontal:
                return (
                    left_open and right_open and not up_required and not down_required
                )
            case Trace.RightDown:
                return (
                    down_open and right_open and not up_required and not left_required
                )
            case Trace.RightUp:
                return (
                    up_open and right_open and not down_required and not left_required
                )
            case Trace.LeftDown:
                return (
                    left_open and down_open and not up_required and not right_required
                )
            case Trace.LeftUp:
                return (
                    left_open and up_open and not down_required and not right_required
                )
            case _:
                return False

    def _possible_damaged_traces(self, board: Board, position: Point) -> set[Trace]:
        x, y = position
        left_open = x > 0 and not board[y][x - 1] in {
            Trace.Obstruction,
            Trace.Vertical,
            Trace.LeftUp,
            Trace.LeftDown,
        }
        right_open = x + 1 < len(board[0]) and not board[y][x + 1] in {
            Trace.Obstruction,
            Trace.Vertical,
            Trace.RightUp,
            Trace.RightDown,
        }
        up_open = y > 0 and not board[y - 1][x] in {
            Trace.Obstruction,
            Trace.Horizontal,
            Trace.LeftUp,
            Trace.RightUp,
        }
        down_open = y + 1 < len(board) and not board[y + 1][x] in {
            Trace.Obstruction,
            Trace.Horizontal,
            Trace.RightDown,
            Trace.LeftDown,
        }
        left_required = x > 0 and board[y][x - 1] in {
            Trace.Horizontal,
            Trace.RightUp,
            Trace.RightDown,
        }
        right_required = x + 1 < len(board[0]) and board[y][x + 1] in {
            Trace.Horizontal,
            Trace.LeftUp,
            Trace.LeftDown,
        }
        up_required = y > 0 and board[y - 1][x] in {
            Trace.Vertical,
            Trace.LeftDown,
            Trace.RightDown,
        }
        down_required = y + 1 < len(board) and board[y + 1][x] in {
            Trace.Vertical,
            Trace.RightUp,
            Trace.LeftUp,
        }
        return {
            trace
            for trace in Trace
            if self._trace_possible(
                trace,
                left_open,
                right_open,
                up_open,
                down_open,
                left_required,
                right_required,
                up_required,
                down_required,
            )
        }

    def _possible_damaged_traces_on_board(
        self, board: Board
    ) -> dict[Point, set[Trace]]:
        return {
            (x, y): self._possible_damaged_traces(board, (x, y))
            for y, row in enumerate(board)
            for x, trace in enumerate(row)
            if trace == Trace.Damaged
        }

    def _fix_trace(
        self,
        board: Board,
        open_traces: dict[Point, set[Trace]],
        prioritised_open_traces: PriorityQueue,
        position: Point,
        trace: Trace,
    ) -> None:
        x, y = position
        board[y][x] = trace
        del open_traces[position]
        left = (x - 1, y)
        right = (x + 1, y)
        up = (x, y - 1)
        down = (x, y + 1)
        if left in open_traces:
            traces = open_traces[left]
            match trace:
                case Trace.Vertical | Trace.RightDown | Trace.RightUp:
                    traces.difference_update(
                        {Trace.Horizontal, Trace.RightUp, Trace.RightDown}
                    )
                case Trace.Horizontal | Trace.LeftDown | Trace.LeftUp:
                    traces.intersection_update(
                        {Trace.Horizontal, Trace.RightUp, Trace.RightDown}
                    )
                case _:
                    raise ValueError
            heapq.heappush(prioritised_open_traces, (len(traces), left))
        if right in open_traces:
            traces = open_traces[right]
            match trace:
                case Trace.Vertical | Trace.LeftDown | Trace.LeftUp:
                    traces.difference_update(
                        {Trace.Horizontal, Trace.LeftUp, Trace.LeftDown}
                    )
                case Trace.Horizontal | Trace.RightDown | Trace.RightUp:
                    traces.intersection_update(
                        {Trace.Horizontal, Trace.LeftUp, Trace.LeftDown}
                    )
                case _:
                    raise ValueError
            heapq.heappush(prioritised_open_traces, (len(traces), right))
        if up in open_traces:
            traces = open_traces[up]
            match trace:
                case Trace.Horizontal | Trace.LeftDown | Trace.RightDown:
                    open_traces[up].difference_update(
                        {Trace.Vertical, Trace.LeftDown, Trace.RightDown}
                    )
                case Trace.Vertical | Trace.LeftUp | Trace.RightUp:
                    open_traces[up].intersection_update(
                        {Trace.Vertical, Trace.LeftDown, Trace.RightDown}
                    )
                case _:
                    raise ValueError
            heapq.heappush(prioritised_open_traces, (len(traces), up))
        if down in open_traces:
            traces = open_traces[down]
            match trace:
                case Trace.Horizontal | Trace.LeftUp | Trace.RightUp:
                    open_traces[down].difference_update(
                        {Trace.Vertical, Trace.LeftUp, Trace.RightUp}
                    )
                case Trace.Vertical | Trace.LeftDown | Trace.RightDown:
                    open_traces[down].intersection_update(
                        {Trace.Vertical, Trace.LeftUp, Trace.RightUp}
                    )
                case _:
                    raise ValueError
            heapq.heappush(prioritised_open_traces, (len(traces), down))

    def _complete_board_for_single_traces_step(
        self,
        board: Board,
        open_traces: dict[Point, set[Trace]],
        prioritised_open_traces: PriorityQueue,
    ) -> bool:
        while prioritised_open_traces:
            number_of_possible_traces, candidate = heapq.heappop(
                prioritised_open_traces
            )
            if candidate in open_traces:
                if number_of_possible_traces == 0:
                    return False  # There is an unsolvable trace.
                if number_of_possible_traces == 1:
                    (trace,) = open_traces[candidate]
                    self._fix_trace(
                        board, open_traces, prioritised_open_traces, candidate, trace
                    )
        return True

    def _complete_board_for_single_traces(self, board: Board) -> bool:
        open_traces = self._possible_damaged_traces_on_board(board)
        prioritised_open_traces = [
            (len(possible_traces), position)
            for position, possible_traces in open_traces.items()
        ]
        heapq.heapify(prioritised_open_traces)
        return self._complete_board_for_single_traces_step(
            board, open_traces, prioritised_open_traces
        )

    def _draw_trace(self, trace: Trace) -> str:
        match trace:
            case Trace.LeftUp:
                return "J"
            case Trace.RightDown:
                return "F"
            case Trace.RightUp:
                return "L"
            case Trace.LeftDown:
                return "7"
            case Trace.Obstruction:
                return "#"
            case Trace.Damaged:
                return "."
            case Trace.Horizontal:
                return "-"
            case Trace.Vertical:
                return "|"

    def _draw_board(self, board: Board) -> str:
        return "\n".join(
            "".join(self._draw_trace(trace) for trace in row) for row in board
        )

    def solve_part1(self, input: Board) -> str:
        self._complete_board_for_single_traces(input)
        result = self._board_cost(input)
        return str(result)

    def _copy_state(
        self,
        board: Board,
        open_traces: dict[Point, set[Trace]],
        prioritised_open_traces: PriorityQueue,
    ) -> tuple[Board, dict[Point, set[Trace]], PriorityQueue]:
        return (
            copy.deepcopy(board),
            copy.deepcopy(open_traces),
            copy.deepcopy(prioritised_open_traces),
        )

    def _line_neighbours(self, board: Board, position: Point) -> tuple[Point, Point]:
        x, y = position
        match board[y][x]:
            case Trace.Vertical:
                return ((x, y - 1), (x, y + 1))
            case Trace.Horizontal:
                return ((x - 1, y), (x + 1, y))
            case Trace.LeftDown:
                return ((x, y + 1), (x - 1, y))
            case Trace.LeftUp:
                return ((x, y - 1), (x - 1, y))
            case Trace.RightDown:
                return ((x, y + 1), (x + 1, y))
            case Trace.RightUp:
                return ((x, y - 1), (x + 1, y))
            case _:
                raise ValueError

    def _trace_at(self, board: Board, position: Point) -> Trace:
        x, y = position
        return board[y][x]

    def _is_on_loop(self, board: Board, position: Point) -> bool:
        initial_trace = self._trace_at(board, position)
        if initial_trace == Trace.Obstruction or initial_trace == Trace.Damaged:
            return False
        loop_members = {position}
        first_neighbours = self._line_neighbours(board, position)
        if any(self._trace_at(board, nb) == Trace.Damaged for nb in first_neighbours):
            return False
        non_loop_neighbours = first_neighbours
        while non_loop_neighbours:
            neighbour = non_loop_neighbours[0]
            if self._trace_at(board, neighbour) == Trace.Damaged:
                return False
            loop_members.add(neighbour)
            non_loop_neighbours = tuple(
                nb
                for nb in self._line_neighbours(board, neighbour)
                if not nb in loop_members
            )
        return True

    def _covered_by_one_loop(self, board: Board) -> bool:
        obstructed_or_reachable = [
            [trace == Trace.Obstruction for trace in row] for row in board
        ]
        for y, row in enumerate(board):
            for x, trace in enumerate(row):
                if trace == Trace.Damaged:
                    return False  # not everything covered
                if trace != Trace.Obstruction:
                    obstructed_or_reachable[y][x] = True
                    unobstructed_neighbours = tuple(
                        (a, b)
                        for a, b in self._line_neighbours(board, (x, y))
                        if not obstructed_or_reachable[b][a]
                    )
                    while unobstructed_neighbours:
                        s, t = unobstructed_neighbours[0]
                        obstructed_or_reachable[t][s] = True
                        unobstructed_neighbours = tuple(
                            (a, b)
                            for a, b in self._line_neighbours(board, (s, t))
                            if not obstructed_or_reachable[b][a]
                        )
                    return all(
                        all(row) for row in obstructed_or_reachable
                    )  # one loop finished
        return True  # The entire board is obstructed, which is valid, but not useful.

    def _try_complete_board_with_single_loop(
        self,
        board: Board,
        open_traces: dict[Point, set[Trace]],
        prioritised_open_traces: PriorityQueue,
    ) -> bool:
        while prioritised_open_traces:
            number_of_possible_traces, candidate = heapq.heappop(
                prioritised_open_traces
            )
            if candidate in open_traces:
                if number_of_possible_traces == 0:
                    return False  # There is an unsolvable trace.
                if number_of_possible_traces == 1:
                    (trace,) = open_traces[candidate]
                    self._fix_trace(
                        board, open_traces, prioritised_open_traces, candidate, trace
                    )
                    if open_traces and self._is_on_loop(board, candidate):
                        return False  # we are on a loop before filling; no need to continue. Only required here, because the trace closing a loop is always fully determines.
                else:
                    for trace in open_traces[candidate]:
                        new_board, new_open, new_priority = self._copy_state(
                            board, open_traces, prioritised_open_traces
                        )
                        self._fix_trace(
                            new_board, new_open, new_priority, candidate, trace
                        )
                        possible = self._try_complete_board_with_single_loop(
                            new_board, new_open, new_priority
                        )
                        if possible:
                            board[:] = copy.deepcopy(new_board)
                            open_traces.clear()
                            open_traces.update(copy.deepcopy(new_open))
                            prioritised_open_traces[:] = copy.deepcopy(new_priority)
                            return True
                    return False
        return self._covered_by_one_loop(board)

    def _complete_board_with_single_loop(self, board: Board) -> bool:
        open_traces = self._possible_damaged_traces_on_board(board)
        prioritised_open_traces = [
            (len(possible_traces), position)
            for position, possible_traces in open_traces.items()
        ]
        heapq.heapify(prioritised_open_traces)
        return self._try_complete_board_with_single_loop(
            board, open_traces, prioritised_open_traces
        )

    def solve_part2(self, input: Board) -> str:
        _works = self._complete_board_with_single_loop(input)
        _check = self._covered_by_one_loop(input)
        result = self._board_cost(input)
        _after = self._draw_board(input)
        return str(result)
