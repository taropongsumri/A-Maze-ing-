# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  maze.py                                           :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: Taro,Sun                                  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 11:59:14 by nsomjaip        #+#    #+#               #
#  Updated: 2026/11/28 14:11:57 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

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

    def __init__(self, data: dict[str, str] | None = None) -> None:
    
        self.grid: list[list[Maze.Cell]] = []
        for i in range(rows):
            row: list[Maze.Cell] = []
            for j in range(collums):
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