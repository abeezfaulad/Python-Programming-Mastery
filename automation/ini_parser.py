"""Parse a small dependency-free INI configuration subset."""


def parse_ini(text: str) -> dict[str, dict[str, str]]:
    """Parse sections and key=value lines; ignore blank lines and comments."""
    result: dict[str, dict[str, str]] = {"": {}}
    section = ""
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith((";", "#")):
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1].strip()
            if not section:
                raise ValueError(f"empty section on line {number}")
            result.setdefault(section, {})
        elif "=" in line:
            key, value = (part.strip() for part in line.split("=", 1))
            if not key:
                raise ValueError(f"empty key on line {number}")
            result[section][key] = value
        else:
            raise ValueError(f"expected key=value on line {number}")
    return result


if __name__ == "__main__":
    print(parse_ini("[server]\nport=8080"))
