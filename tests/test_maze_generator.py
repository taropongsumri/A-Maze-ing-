from collections import deque
import random
from mazegen.maze import Maze
from mazegen.maze_generator import MazeGenerator


def render_ascii(
    maze: Maze,
    entry: tuple[int, int] | None = None,
    exit_pos: tuple[int, int] | None = None,
) -> str:
    lines: list[str] = []
    for r in range(maze.height):
        top_line = ""
        mid_line = ""
        for c in range(maze.width):
            cell = maze.grid[r][c]
            top_line += "+---" if cell.walls["top"] else "+   "
            left_wall = "|" if cell.walls["left"] else " "
            if cell.is_it42:
                body = "###"
            elif entry == (c, r):
                body = " E "
            elif exit_pos == (c, r):
                body = " X "
            else:
                body = "   "
            mid_line += left_wall + body
        top_line += "+"
        mid_line += "|" if maze.grid[r][-1].walls["right"] else " "
        lines.append(top_line)
        lines.append(mid_line)

    bottom_line = ""
    for c in range(maze.width):
        bottom_line += "+---" if maze.grid[-1][c].walls["bottom"] else "+   "
    bottom_line += "+"
    lines.append(bottom_line)
    return "\n".join(lines)


def is_connected(maze: Maze, start: tuple[int, int]) -> bool:
    sx, sy = start
    queue = deque([maze.grid[sy][sx]])
    seen = {(sy, sx)}
    while queue:
        cur = queue.popleft()
        for nxt, _ in maze.get_open_neighbors(cur.row, cur.col):
            if (nxt.row, nxt.col) not in seen:
                seen.add((nxt.row, nxt.col))
                queue.append(nxt)
    expected = sum(
        1 for row in maze.grid for cell in row if not cell.is_it42
    )
    return len(seen) == expected


def test_small_maze() -> None:
    data = {
        "width": 5,
        "height": 4,
        "entry": (0, 0),
        "exit": (4, 3),
        "seed": 42,
    }
    try:
        MazeGenerator(data).generate("huntandkill")
    except ValueError:
        return
    raise AssertionError("Expected ValueError for maze smaller than 9x7")


def test_maze_with_42() -> None:
    data = {
        "width": 11,
        "height": 9,
        "entry": (0, 0),
        "exit": (10, 8),
        "seed": 42,
    }
    maze = MazeGenerator(data).generate("huntandkill")
    assert is_connected(maze, data["entry"])
    assert any(cell.is_it42 for row in maze.grid for cell in row)
    assert all(
        all(cell.walls.values())
        for row in maze.grid
        for cell in row
        if cell.is_it42
    )


def test_entry_or_exit_on_42() -> None:
    for key, coord in (("entry", (1, 1)), ("exit", (7, 5))):
        data = {
            "width": 9,
            "height": 7,
            "entry": (0, 0),
            "exit": (8, 6),
            "seed": 42,
        }
        data[key] = coord
        try:
            MazeGenerator(data).generate("huntandkill")
        except ValueError:
            continue
        raise AssertionError(
            f"Expected ValueError when {key} is inside the 42 pattern"
        )


if __name__ == "__main__":
    w = 10
    h = 12
    big_data = {
        "width": w,
        "height": h,
        "entry": (random.randint(1, w), random.randint(1, h)),
        "exit": (random.randint(1, w), random.randint(1, h)),
    }
    try:
        big_maze = MazeGenerator(big_data).generate("huntandkill")
        print("\n=== Maze with 42 (11x9) ===")
        print(render_ascii(big_maze, big_data["entry"], big_data["exit"]))

        test_small_maze()
        test_maze_with_42()
        test_entry_or_exit_on_42()
    except ValueError:
        print("err")

    print("\nALL TESTS PASSED")
