import sys

from mazegen.maze_generator import MazeGenerator
from sort.bfs_sort import solve
from utils.config_parser import build_config, parse_lines


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        return

    content = openfile(sys.argv[1])
    if content is None:
        return

    maze_detail = parse_lines(content)
    if maze_detail is None:
        return

    params = build_config(maze_detail)
    if params is None:
        return

    generator = MazeGenerator({
        "width": params["width"],
        "height": params["height"],
        "entry": params["entry"],
        "exit": params["exit"],
        "perfect": params["perfect"],
        "seed": params["seed"],
    })
    algorithm = params["algorithm"]
    if algorithm == "recursive_backtracker":
        algorithm = "huntandkill"
    maze = generator.generate(algorithm)

    path = solve(maze, params["entry"], params["exit"])
    if path is None:
        print("Error: no path from ENTRY to EXIT")
        return

    print(path)


def openfile(path: str) -> str | None:
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    except OSError as exc:
        print(f"Error: cannot open '{path}': {exc}")
        return None


if __name__ == "__main__":
    main()
