# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  huntandkill.py                                    :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: Taro,Sun                                  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/11/28 21:50:52 by nsomjaip        #+#    #+#               #
#  Updated: 2026/11/28 23:30:21 by nsomjaip        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


import random

from .maze import Maze


def hunt(maze: Maze, rng: random.Random) -> Maze.Cell | None:
    # Step 1: วนลูปทีละแถว ทีละคอลัมน์ใน maze.grid
    # Step 2: ข้ามช่องที่ cell.visited หรือ cell.is_it42 เป็น True
    # Step 3: ดึงเพื่อนบ้านจาก maze.get_neighbors(cell.row, cell.col)
    #         แล้วกรองเฉพาะเพื่อนบ้านที่ neighbor.visited and not neighbor.is_it42
    # Step 4: ถ้ามีเพื่อนบ้านที่เข้าเงื่อนไข:
    #         - สุ่มเลือก 1 ช่องด้วย rng.choice(...)
    #         - เรียก maze.remove_wall(cell, neighbor, direction)
    #         - ตั้ง cell.visited = True
    #         - return cell
    # Step 5: ถ้าวนครบทั้งตารางแล้วไม่เจอเลย ให้ return None
    pass


def huntandkill(maze: Maze) -> None:

    x1, y1 = maze.config["entry"]
    start: Maze.Cell = maze.grid[x1][y1]
    x2, y2 = maze.config["exit"]
    end: Maze.Cell = maze.grid[x2][y2]
    if start.visited or end.visited:
        return

    cur = start
    while cur:
        cur.visited = True
        cur_next, direction = random.choice(maze.get_open_neighbors(cur.row, cur.col))

    # Step 2: วนลูป while cur is not None:
    #   [Kill Phase] วนลูปเดินสุ่มไปเรื่อยๆ:
    #     - ดึงเพื่อนบ้านจาก maze.get_neighbors(cur.row, cur.col)
    #     - กรองเฉพาะช่องที่ not cell.visited and not cell.is_it42
    #     - ถ้าไม่มี (ทางตัน): break ออกจาก Kill Phase
    #     - ถ้ามี: สุ่มเลือก (next_cell, direction) ด้วย rng.choice(...)
    #              เรียก maze.remove_wall(cur, next_cell, direction)
    #              ตั้ง next_cell.visited = True
    #              ย้าย cur = next_cell

    #   [Hunt Phase] เมื่อเดินชนทางตัน:
    #     - cur = _hunt(maze, rng)
    pass
random.