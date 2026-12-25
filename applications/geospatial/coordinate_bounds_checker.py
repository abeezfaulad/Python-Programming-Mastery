"""Validate latitude and longitude numeric ranges. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [
        {
            "coordinate": p,
            "valid": -90 <= float(p[0]) <= 90 and -180 <= float(p[1]) <= 180,
        }
        for p in data["points"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
