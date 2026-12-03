# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  maze_generator.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 16:51:01 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/03 14:12:48 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import random
import typing

from .huntandkill import huntandkill
from .maze import Maze


class Pattern42():
    PATTERN: list[tuple[int, int]] = [
        (0, 0), (0, 4), (0, 5), (0, 6),
        (1, 0), (1, 6),
        (2, 0), (2, 1), (2, 2), (2, 4), (2, 5), (2, 6),
        (3, 2), (3, 4),
        (4, 2), (4, 4), (4, 5), (4, 6),
    ]


class Algolist():
    ALGO_LIST: list[str] = ["huntandkill"]


class MazeGenerator:
    def __init__(self, data: dict[str, typing.Any]) -> None:
        self.data = data

    def check_size(self) -> bool:
        return self.maze.height >= 7 and self.maze.width >= 9

    def place_42(self) -> None:
        start_r = (self.maze.height - 5) // 2
        start_c = (self.maze.width - 7) // 2

        pattern_coords = {
            (col + start_c, row + start_r) for row, col in Pattern42.PATTERN
        }

        entry = tuple(self.data["entry"]) if "entry" in self.data else None
        exit_pos = tuple(self.data["exit"]) if "exit" in self.data else None
        if entry in pattern_coords or exit_pos in pattern_coords:
            raise ValueError("Entry or exit cannot be inside the 42 pattern")
        for row, col in Pattern42.PATTERN:
            self.maze.grid[row + start_r][col + start_c].is_it42 = True

    def generate(self, algo_name: str) -> Maze:
        if algo_name not in Algolist.ALGO_LIST:
            raise ValueError(f"Unknown algorithm: {algo_name}")

        self.maze = Maze(self.data)

        if not self.check_size():
            raise ValueError("Size is small: Minimum = 9 * 7")

        self.place_42()

        rng = random.Random(self.data.get("seed"))
        if rng is None:
            rng = random.Random()

        if algo_name == "huntandkill":
            huntandkill(self.maze, rng)
        if not self.maze.config.get("perfect", True):
            self.bomb_deadend(rng)
        self.maze.reset_visited()
        return self.maze

    def find_deadend(self) -> list[Maze.Cell]:
        deadend_cell: list[Maze.Cell] = []
        for row in self.maze.grid:
            for cell in row:
                if sum(cell.walls.values()) == 3 and not cell.is_it42:
                    deadend_cell.append(cell)
        return deadend_cell

    def bomb_deadend(self, rng: random.Random | None = None) -> None:
        if rng is None:
            rng = random.Random()
        deadend = self.find_deadend()
        for cell in deadend:
            if sum(cell.walls.values()) == 3:
                wall = self.maze.get_not_open_neighbors(cell.row, cell.col)
                if wall:
                    neighbor, direction = rng.choice(wall)
                    self.maze.remove_wall(cell, neighbor, direction)
