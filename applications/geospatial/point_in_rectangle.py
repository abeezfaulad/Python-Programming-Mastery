"""Check whether points fall inside an inclusive rectangular extent. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    b = data["bounds"]
    return [
        b["west"] <= x[1] <= b["east"] and b["south"] <= x[0] <= b["north"]
        for x in data["points"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
