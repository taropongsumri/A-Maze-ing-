# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  huntandkill.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: Taro,Sun                                  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 21:50:52 by nsomjaip        #+#    #+#               #
#  Updated: 2026/11/29 17:37:44 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


import random

from .maze import Maze

LOOP_RATIO = 0.1


def _corner_candidates(maze: Maze,
                       cell: Maze.Cell,
                       direction: str) -> list[tuple[int, int]]:
    if direction == "right":
        rows = range(cell.row - 2, cell.row + 1)
        cols = range(cell.col - 1, cell.col + 1)
    else:
        rows = range(cell.row - 1, cell.row + 1)
        cols = range(cell.col - 2, cell.col + 1)
    return [
        (row, col)
        for row in rows
        for col in cols
        if 0 <= row <= maze.height - 3 and 0 <= col <= maze.width - 3
    ]


def _block_open(maze: Maze, top: int, left: int) -> bool:
    """Return True when every internal wall of a 3x3 block is open."""
    for row in range(top, top + 3):
        for col in range(left, left + 3):
            cell = maze.grid[row][col]
            if col < left + 2 and cell.walls["right"]:
                return False
            if row < top + 2 and cell.walls["bottom"]:
                return False
    return True


def _creates_3x3(
    maze: Maze, cell: Maze.Cell, next_cell: Maze.Cell, direction: str
) -> bool:
    """Check whether opening this wall would create a 3x3 open area."""
    opposite = Maze.OPPOSITE[direction]
    old_wall = cell.walls[direction]
    old_opposite = next_cell.walls[opposite]
    maze.remove_wall(cell, next_cell, direction)
    try:
        return any(
            _block_open(maze, top, left)
            for top, left in _corner_candidates(maze, cell, direction)
        )
    finally:
        cell.walls[direction] = old_wall
        next_cell.walls[opposite] = old_opposite


def make_imperfect(
    maze: Maze, rng: random.Random, ratio: float = LOOP_RATIO
) -> int:
    """Open extra walls to create loops, never a 3x3 open area."""
    candidates: list[tuple[Maze.Cell, Maze.Cell, str]] = []
    for row in range(maze.height):
        for col in range(maze.width):
            cell = maze.grid[row][col]
            if cell.is_it42:
                continue
            if col + 1 < maze.width:
                neighbor = maze.grid[row][col + 1]
                if not neighbor.is_it42 and cell.walls["right"]:
                    candidates.append((cell, neighbor, "right"))
            if row + 1 < maze.height:
                neighbor = maze.grid[row + 1][col]
                if not neighbor.is_it42 and cell.walls["bottom"]:
                    candidates.append((cell, neighbor, "bottom"))

    rng.shuffle(candidates)
    cells = sum(
        1 for row in maze.grid for cell in row if not cell.is_it42
    )
    target = max(1, int(cells * ratio))
    opened = 0
    for cell, neighbor, direction in candidates:
        if opened >= target:
            break
        if _creates_3x3(maze, cell, neighbor, direction):
            continue
        maze.remove_wall(cell, neighbor, direction)
        opened += 1
    return opened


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

    perfect = maze.config.get("perfect", True)
    if not perfect:
        make_imperfect(maze, rng)
