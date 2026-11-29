# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  huntandkill.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: Taro,Sun                                  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 21:50:52 by nsomjaip        #+#    #+#               #
#  Updated: 2026/11/29 09:41:35 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


import random

from .maze import Maze


def hunt(maze: Maze) -> Maze.Cell | None:
    for i in range(maze.height):
        for j in range(maze.width):
            cell = maze.grid[i][j]
            if not cell.visited and not cell.is_it42:
                visited_neighbors: list[tuple[Maze.Cell, str]] = [
                    (neighbor, direction)
                    for neighbor, direction in maze.get_neighbors(i, j)
                    if neighbor.visited and not neighbor.is_it42
                ]
                if visited_neighbors:
                    cur_next, direction = random.choice(visited_neighbors)
                    maze.remove_wall(cell, cur_next, direction)
                    cell.visited = True
                    return cell
    return None


def huntandkill(maze: Maze) -> None:
    x1, y1 = maze.config["entry"]
    start: Maze.Cell = maze.grid[x1][y1]
    x2, y2 = maze.config["exit"]
    end: Maze.Cell = maze.grid[x2][y2]
    if start.is_it42 or end.is_it42:
        return

    cur = start
    while cur:
        while True:
            cur.visited = True
            unvisited_neighbors: list[tuple[Maze.Cell, str]] = [
                (neighbor, direction)
                for neighbor, direction in maze.get_neighbors(cur.row, cur.col)
                if not neighbor.visited and not neighbor.is_it42
            ]
            if unvisited_neighbors:
                cur_next, direction = random.choice(unvisited_neighbors)
                maze.remove_wall(cur, cur_next, direction)
                cur = cur_next
            else:
                break
        cur = hunt(maze)
