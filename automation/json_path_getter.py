"""Read nested JSON-like values through a dotted dictionary path."""

from typing import Any


def get_path(data: Any, path: str, default: Any = None) -> Any:
    """Return the nested value, or default if any dictionary key is absent."""
    current = data
    if not path:
        return data
    for segment in path.split("."):
        if not isinstance(current, dict) or segment not in current:
            return default
        current = current[segment]
    return current


if __name__ == "__main__":
    print(get_path({"service": {"port": 8080}}, "service.port"))
