import sys

from mazegen.config_parser import parse_lines


def main() -> None:
    """Run the generator with the config file given on the command line."""
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt")
        return

    content = openfile(sys.argv[1])
    if content is None:
        return

    print(f"parse_lines(content)")


def openfile(path: str) -> str | None:
    """Return file content, or None if the file cannot be read."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    except OSError as exc:
        print(f"Error: cannot open '{path}': {exc}")
        return None


if __name__ == "__main__":
    main()