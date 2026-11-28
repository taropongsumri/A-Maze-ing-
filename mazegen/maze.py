# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  maze.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: Taro,Sun                                  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 11:59:14 by nsomjaip        #+#    #+#               #
#  Updated: 2026/11/28 15:31:31 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import typing


class Maze:
    class Cell:

        def __init__(self):
            self.walls: dict[str, bool] = {
                "top": True,
                "bottom": True,
                "left": True,
                "right": True
            }
            self.visited = False

    def __init__(self, data: dict[str, typing.Any] | None = None) -> None:

        self.grid: list[list[Maze.Cell]] = []
        self.config = data
        for i in range(self.config["HEIGHT"]):
            row: list[Maze.Cell] = []
            for j in range(self.config["WIDTH"]):
                row.append(Maze.Cell())
            self.grid.append(row)

    def remove_wall(self, cur: Cell, next_cell: Cell, direction: str) -> None:

        if not self.is_valid_removal(cur, next_cell, direction):
            return
        else:
            cur.walls[direction] = False

            opposite: dict[str, str] = {
                "top": "bottom",
                "bottom": "top",
                "left": "right",
                "right": "left"
            }

            next_cell.walls[opposite[direction]] = False

    def get_neighbors(self, row: int, col: int):
        pass

    def get_open_neighbors(self, row: int, col: int):
        pass

    def reset_visited(self) -> None:
        pass
