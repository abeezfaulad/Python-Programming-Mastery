"""Build a single-elimination bracket from entrants. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    names = list(data["entrants"])
    size = 1
    while size < len(names):
        size *= 2
    names += [None] * (size - len(names))
    return [[names[i], names[i + 1]] for i in range(0, size, 2)]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
