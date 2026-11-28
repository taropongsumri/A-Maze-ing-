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
    """A 2D grid-based maze composed of Cell objects.

    Attributes:
        grid (list[list[Cell]]): 2D grid of Cell objects.
    """

    class Cell:
        """A single maze cell.

        Attributes:
            walls (dict[str, bool]): Wall presence by direction (top/bottom/left/right).
            visited (bool): Whether visited during generation. Defaults to False.
        """

        def __init__(self):
            self.walls: dict[str, bool] = {
                "top": True,
                "bottom": True,
                "left": True,
                "right": True
            }
            self.visited = False

    def __init__(self, rows: int, collums: int):
        """Initialize the maze grid with all walls intact.

        Args:
            rows (int): Number of rows.
            collums (int): Number of columns.
        """
        self.grid: list[list[Maze.Cell]] = []
        for i in range(rows):
            row: list[Maze.Cell] = []
            for j in range(collums):
                row.append(Maze.Cell())
            self.grid.append(row)

    def remove_wall(self, cur: Cell, next_cell: Cell, direction: str) -> None:
        """Remove the shared wall between two adjacent cells.
        Args:
            current (Cell): Source cell.
            next_cell (Cell): Adjacent cell in the given direction.
            direction (str): One of 'top', 'bottom', 'left', 'right'.
        """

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
