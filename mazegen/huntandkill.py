# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  huntandkill.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: Taro,Sun                                  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 21:50:52 by nsomjaip        #+#    #+#               #
#  Updated: 2026/11/29 16:45:51 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


import random

from .maze import Maze


def hunt(maze: Maze, rng: random.Random) -> Maze.Cell | None:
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
                    cur_next, direction = rng.choice(visited_neighbors)
                    maze.remove_wall(cell, cur_next, direction)
                    cell.visited = True
                    return cell
    return None


def get_start_cell(maze: Maze) -> Maze.Cell | None:
    if "entry" in maze.config:
        x1, y1 = maze.config["entry"]
        if 0 <= y1 < maze.height and 0 <= x1 < maze.width:
            start = maze.grid[y1][x1]
            if not start.is_it42:
                return start
    for row in maze.grid:
        for cell in row:
            if not cell.is_it42:
                return cell
    return None


def huntandkill(maze: Maze, rng: random.Random | None = None) -> None:
    if rng is None:
        rng = random.Random()

    cur: Maze.Cell | None = get_start_cell(maze)
    while cur is not None:
        while True:
            cur.visited = True
            unvisited_neighbors: list[tuple[Maze.Cell, str]] = [
                (neighbor, direction)
                for neighbor, direction in maze.get_neighbors(cur.row, cur.col)
                if not neighbor.visited and not neighbor.is_it42
            ]
            if unvisited_neighbors:
                cur_next, direction = rng.choice(unvisited_neighbors)
                maze.remove_wall(cur, cur_next, direction)
                cur = cur_next
            else:
                break
        cur = hunt(maze, rng)

    if not maze.config["perfect"]:
        
