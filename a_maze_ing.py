import sys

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

    print(params)
    # generator = MazeGenerator(**params)
    # maze = generator.generate()


def openfile(path: str) -> str | None:
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    except OSError as exc:
        print(f"Error: cannot open '{path}': {exc}")
        return None


if __name__ == "__main__":
    main()
