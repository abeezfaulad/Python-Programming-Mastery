"""Build a pairwise great-circle distance matrix for coordinates. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import math
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    p = data["points"]
    return [
        [
            6371.0088
            * 2
            * math.asin(
                math.sqrt(
                    math.sin(math.radians(b[0] - a[0]) / 2) ** 2
                    + math.cos(math.radians(a[0]))
                    * math.cos(math.radians(b[0]))
                    * math.sin(math.radians(b[1] - a[1]) / 2) ** 2
                )
            )
            for b in p
        ]
        for a in p
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
