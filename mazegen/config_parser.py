def parse_lines(content: str) -> dict[str, str] | None:
    """Turn config text into a key/value dictionary."""
    data: dict[str, str] = {}
    for lineno, raw_line in enumerate(content.splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            print(f"Error line {lineno}: expected KEY=VALUE")
            return None
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()
        if not key:
            print(f"Error line {lineno}: empty key")
            return None
        if key in data:
            print(f"Error line {lineno}: duplicate key '{key}'")
            return None
        data[key] = value
    return data