from .day_solver import DaySolver

type Coordinate = int
type Point = tuple[Coordinate, Coordinate]
type Square = tuple[
    Point, Point
]  # We determine a square by its downward-facing edge from a top (min second coodinate) corner in clock-wise direction
type TreeLine = set[Coordinate]
type TreeLineMap = dict[Coordinate, TreeLine]


class Day3Solver(DaySolver[tuple[TreeLineMap, TreeLineMap]]):
    def _row_map(self, forest: list[list[str]]) -> TreeLineMap:
        rows = [{x for (x, v) in enumerate(line) if v == "#"} for line in forest]
        row_map = {y: row for (y, row) in enumerate(rows) if row}
        return row_map

    def parse(self, input: str) -> tuple[TreeLineMap, TreeLineMap]:
        forest = [[v for v in line] for line in input.splitlines()]
        row_map = self._row_map(forest)
        transposed_forest = [list(col) for col in zip(*forest)]
        column_map = self._row_map(transposed_forest)
        return (row_map, column_map)

    def _grid_squares(
        self, row_map: TreeLineMap, column_map: TreeLineMap
    ) -> set[Square]:
        squares: set[Square] = set()
        for y_0 in sorted(row_map.keys()):
            row_trees = sorted(row_map[y_0])
            for i, x_0 in enumerate(row_trees):
                potential_y_1s = column_map[x_0]
                for x_1 in row_trees[i + 1 : :]:
                    y_1 = y_0 + (x_1 - x_0)
                    if y_1 in potential_y_1s and y_1 in column_map[x_1]:
                        squares.add(((x_1, y_0), (x_1, y_1)))
        return squares

    def solve_part1(self, input: tuple[TreeLineMap, TreeLineMap]) -> str:
        row_map, column_map = input
        squares = self._grid_squares(row_map, column_map)
        return str(len(squares))

    def _is_rotated_square(
        self, row_map: TreeLineMap, edge_between_trees: Square
    ) -> bool:
        ((x_0, y_0), (x_1, y_1)) = edge_between_trees
        x_2, y_2 = x_1 - (y_1 - y_0), y_1 + (x_1 - x_0)
        x_3, y_3 = x_0 - (y_1 - y_0), y_0 + (x_1 - x_0)
        return (y_2 in row_map and x_2 in row_map[y_2]) and (
            y_3 in row_map and x_3 in row_map[y_3]
        )

    def _rotated_squares(self, row_map: TreeLineMap) -> set[Square]:
        rows = sorted(row_map.keys())
        potential_squares = (
            ((x_0, y_0), (x_1, y_1))
            for i, y_0 in enumerate(rows)
            for x_0 in row_map[y_0]
            for y_1 in rows[i + 1 : :]
            for x_1 in row_map[y_1]
            if x_1 >= x_0
        )
        squares = {
            edge for edge in potential_squares if self._is_rotated_square(row_map, edge)
        }
        return squares

    def solve_part2(self, input: tuple[TreeLineMap, TreeLineMap]) -> str:
        row_map, _column_map = input
        squares = self._rotated_squares(row_map)
        return str(len(squares))
