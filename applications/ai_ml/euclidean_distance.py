"""Calculate Euclidean distances from a query vector. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import math
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    q = data["query"]
    return [
        {"index": i, "distance": math.dist(q, v)} for i, v in enumerate(data["vectors"])
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
