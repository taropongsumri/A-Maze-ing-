# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  maze_generator.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 16:51:01 by nsomjaip        #+#    #+#               #
#  Updated: 2026/12/05 02:16:44 by nsomjaip        ###   ########.fr        #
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
    ALGO_LIST: list[str] = ["huntandkill", "kruskal"]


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

    def is_open_3x3(self, r0: int, c0: int) -> bool:
        #ไล่ทุกตัวที่เป็นไปได้ทั้งหมด โดย row[index + 3]
        # col [index + 2]
        for r in range(r0, r0 + 3):
            for c in range(c0, c0 + 2):
                if (self.maze.grid[r][c].walls["right"]
                        or self.maze.grid[r][c + 1].walls["left"]):
                    return False
        for r in range(r0, r0 + 2):
            for c in range(c0, c0 + 3):
                if (self.maze.grid[r][c].walls["bottom"]
                        or self.maze.grid[r + 1][c].walls["top"]):
                    return False
        return True

    def has_open_3x3_around(self, row: int, col: int) -> bool:
        # max เอาไว้กันสูงเกิน index[0] ส่วน min เอาไว้กันเกิน index[row]
        # ที่max-2เพราะเราจะดู 2 ตัวบนจาก cell
        # ที่min-3เพราะเราอยากได้[height-1]+2
        # แล้วที่ต้องเติม + 1 เพราะมันเป็นrange
        for r0 in range(max(0, row - 2), min(self.maze.height - 3, row) + 1):
            for c0 in range(max(0, col - 2), min(self.maze.width - 3, col) + 1):
                if self.is_open_3x3(r0, c0):
                    return True
        return False

    def bomb_deadend(self, rng: random.Random) -> None:
        deadend: list[Maze.Cell] = self.find_deadend()
        for cell in deadend:
            # เพราะมีเคสที่ตอนแรกเป็นทางตันแต่มีตัวอื่นที่แก้แล้วเราเลยcheckอีกรอบ
            if sum(cell.walls.values()) == 3:
                wall = self.maze.get_not_open_neighbors(cell.row, cell.col)
                if wall:
                    rng.shuffle(wall)
                    # shuf เพราะไม่อยากBias ให้เอาแต่ตัวด้านบนก่อน
                    for neighbor, direction in wall:
                        self.maze.remove_wall(cell, neighbor, direction)
                        if self.has_open_3x3_around(cell.row, cell.col):
                            # ถ้าลองตรวจสอบแล้วไม่ 3x3 รอบทิศ
                            cell.walls[direction] = True
                            neighbor.walls[Maze.OPPOSITE[direction]] = True
                        else:
                            break
