# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  maze_generator.py                                 :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: Taro,Sun                                  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 16:51:01 by nsomjaip        #+#    #+#               #
#  Updated: 2026/11/28 20:26:10 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

from .maze import Maze
import typing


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
        self.algo_list: list[str] = []

    def check_size(self) -> bool:
        if self.maze.height < 7 or self.maze.width < 9:
            return False
        else:
            return True

    def generate(self, algo_name: str) -> Maze:
        if self.check_size():
            # ต้องทำเพราะ ถ้าไม่มี จะfloat แทน int
            start_r = (self.maze.height - 5) // 2
            # ต้องทำเพราะ ถ้าไม่มี จะfloat แทน int
            start_c = (self.maze.width - 7) // 2
            for row, col in self.PATTERN_42:
                self.maze.grid[row + start_r][col + start_c].is_it42 = True
                # วาง block โดยเอาpattern มา + จุดเริ่มต้น
                # (เป็นจุดcenter ที่เราหาไว้แล้ว)
        else:
            return
        if algo_name not in self.algo_list:
            raise ValueError(f"Unknown algorithm: {algo_name}")
        else:
            pass
            # 2. รันอัลกอริทึมสร้างเขาวงกต (เช่น DFS / Prim)
            # โดยเรียก self.maze.get_neighbors(...) และ self.maze.remove_wall(...)
        return self.maze
