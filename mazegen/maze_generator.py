# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  maze_generator.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: Taro,Sun                                  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 16:51:01 by nsomjaip        #+#    #+#               #
#  Updated: 2026/11/29 10:54:34 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import random
import typing

from .huntandkill import huntandkill
from .maze import Maze


class MazeGenerator:
    def __init__(self, data: dict[str, typing.Any]) -> None:
        self.data = data
        self.maze = Maze(data)
        self.PATTERN_42 = [
            (0, 0), (0, 4), (0, 5), (0, 6),
            (1, 0), (1, 6),
            (2, 0), (2, 1), (2, 2), (2, 4), (2, 5), (2, 6),
            (3, 2), (3, 4),
            (4, 2), (4, 4), (4, 5), (4, 6),
        ]
        self.algo_list: list[str] = ["huntandkill"]

    def check_size(self) -> bool:
        return self.maze.height >= 7 and self.maze.width >= 9

    def place_42(self) -> None:
        start_r = (self.maze.height - 5) // 2
        start_c = (self.maze.width - 7) // 2
        pattern_coords = {
            (col + start_c, row + start_r) for row, col in self.PATTERN_42
        }
        entry = tuple(self.data["entry"]) if "entry" in self.data else None
        exit_pos = tuple(self.data["exit"]) if "exit" in self.data else None
        if entry in pattern_coords or exit_pos in pattern_coords:
            raise ValueError("Entry or exit cannot be inside the 42 pattern")
        for row, col in self.PATTERN_42:
            self.maze.grid[row + start_r][col + start_c].is_it42 = True

    def generate(self, algo_name: str) -> Maze:
        if algo_name not in self.algo_list:
            raise ValueError(f"Unknown algorithm: {algo_name}")
        if not self.check_size():
            raise ValueError("Size is small: Minimum = 9 * 7")

        self.maze = Maze(self.data)
        self.place_42()
        rng = random.Random(self.data.get("seed"))

        if algo_name == "huntandkill":
            huntandkill(self.maze, rng)
        return self.maze
