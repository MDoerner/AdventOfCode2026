import re
from collections.abc import Callable

from .day_solver import DaySolver

type Node = int
type GridSquare = set[Node]
type GridNet = dict[Node, set[Node]]
type Coordinate = int
type Point = tuple[Coordinate, Coordinate]
type Unfolding = dict[Node, Point]


class Day6Solver(DaySolver[GridNet]):
    def _parse_spec(self, spec: str) -> tuple[Node, set[Node]]:
        main_m = re.fullmatch(r"(\d+)-((\d|,)+)", spec)
        if not main_m:
            raise ValueError
        node = int(main_m.group(1))
        target_texts = main_m.group(2).split(",")
        targets = {int(target) for target in target_texts}
        return (node, targets)

    def parse(self, input: str) -> GridNet:
        specs = [self._parse_spec(line) for line in input.splitlines()]
        net = {node: targets for node, targets in specs}
        for node, targets in specs:
            for target in targets:
                reverse_targets = net.get(target, set())
                if not node in reverse_targets:
                    reverse_targets.add(node)
                    net[target] = reverse_targets
        return net

    def _inner_boder(self, net: GridNet, square: GridSquare) -> set[Node]:
        return {node for node in square if len(net[node].intersection(square)) < 4}

    def solve_part1(self, input: GridNet) -> str:
        candidates = set(input.keys())
        while len(candidates) > 1:
            inner_boder = self._inner_boder(input, candidates)
            candidates.difference_update(inner_boder)
        (center,) = candidates
        return str(center)

    def _unoriented_unit_unfolding(self, net: GridNet) -> Unfolding:
        corners = (node for node, targets in net.items() if len(targets) == 2)
        start = corners.__next__()
        start_neighbours = [node for node in net[start]]
        right_border = [start_neighbours[0]]
        lower_border = [start_neighbours[1]]
        (corner,) = (
            node
            for node, targets in net.items()
            if node != start and net[start] <= targets
        )
        unfolding = {
            start: (0, 0),
            start_neighbours[0]: (1, 0),
            start_neighbours[1]: (0, 1),
            corner: (1, 1),
        }
        layer = 1
        open_nodes = set(net.keys()).difference([start, corner] + start_neighbours)
        while open_nodes:
            layer += 1
            right_border = [
                node
                for (node,) in (
                    net[border_node].intersection(open_nodes)
                    for border_node in right_border
                )
            ]
            (last_right_border,) = (
                node for node in open_nodes if {corner, right_border[-1]} <= net[node]
            )
            right_border.append(last_right_border)
            for y, border_node in enumerate(right_border):
                unfolding[border_node] = (layer, y)
                open_nodes.remove(border_node)
            lower_border = [
                node
                for (node,) in (
                    net[border_node].intersection(open_nodes)
                    for border_node in lower_border
                )
            ]
            (last_lower_border,) = (
                node for node in open_nodes if {corner, lower_border[-1]} <= net[node]
            )
            lower_border.append(last_lower_border)
            for x, border_node in enumerate(lower_border):
                unfolding[border_node] = (x, layer)
                open_nodes.remove(border_node)
            (corner,) = (
                node
                for node in open_nodes
                if {last_right_border, last_lower_border} <= net[node]
            )
            unfolding[corner] = (layer, layer)
            open_nodes.remove(corner)
        return unfolding

    def _coordinate_transformer(
        self,
        config: tuple[Point, Point, Point],
        grid_config: tuple[Point, Point, Point],
    ) -> Callable[[Point], Point]:
        affine_unit_base = grid_config[0]
        unit_x1, unit_y1 = (
            c1 - cb for (cb, c1) in zip(affine_unit_base, grid_config[1])
        )
        unit_x2, unit_y2 = (
            c1 - cb for (cb, c1) in zip(affine_unit_base, grid_config[2])
        )
        determinant = unit_x1 * unit_y2 - unit_x2 * unit_y1
        inverse_x1 = unit_y2
        inverse_x2 = -unit_x2
        inverse_y1 = -unit_y1
        inverse_y2 = unit_x1

        affine_target_base = config[0]
        tartget_x1, tartget_y1 = (
            c1 - cb for (cb, c1) in zip(affine_target_base, config[1])
        )
        tartget_x2, tartget_y2 = (
            c1 - cb for (cb, c1) in zip(affine_target_base, config[2])
        )
        transformation_matrix = (
            (
                inverse_x1 * tartget_x1 + inverse_y1 * tartget_x2,
                inverse_x2 * tartget_x1 + inverse_y2 * tartget_x2,
            ),
            (
                inverse_x1 * tartget_y1 + tartget_y2 * inverse_y1,
                tartget_y1 * inverse_x2 + tartget_y2 * inverse_y2,
            ),
        )

        def transformer(p: Point) -> Point:
            x, y = p
            a = x - affine_unit_base[0]
            b = y - affine_unit_base[1]

            return (
                (transformation_matrix[0][0] * a + transformation_matrix[0][1] * b)
                // determinant
                + affine_target_base[0],
                (transformation_matrix[1][0] * a + transformation_matrix[1][1] * b)
                // determinant
                + affine_target_base[1],
            )

        return transformer

    def _net_coordinates(
        self, unfolding: Unfolding, config: tuple[Point, Point, Point]
    ) -> Unfolding:
        coord_transformer = self._coordinate_transformer(
            config, (unfolding[1], unfolding[2], unfolding[3])
        )
        return {node: coord_transformer(coords) for node, coords in unfolding.items()}

    def _solve_part2_for_config(
        self, config: tuple[Point, Point, Point], target: Node, net: GridNet
    ) -> Point:
        unfolding = self._unoriented_unit_unfolding(net)
        net_coordinates = self._net_coordinates(unfolding, config)
        return net_coordinates[target]

    def solve_part2(self, input: GridNet) -> str:
        x, y = self._solve_part2_for_config(((47, 30), (29, 59), (56, 35)), 2026, input)
        return f"{x},{y}"
