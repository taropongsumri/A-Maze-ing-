# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  maze_generator.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: nsomjaip <nsomjaip@student.42.fr>         +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 11:18:47 by nsomjaip        #+#    #+#               #
#  Updated: 2026/11/28 11:33:29 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

class Maze:
    class Cell:
        def __init__(self):
            self.walls = {
                "top": True,
                "bottom": True,
                "left": True,
                "right": True
            }
            self.visited = False

    def __init__(self, rows: int, collums: int):
        self.grid: list[list] = []
        for i in range(rows):
            row: list[Maze.Cell] = []
            for j in range(collums):
                row.append(Maze.Cell())
