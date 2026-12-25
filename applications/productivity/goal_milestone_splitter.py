"""Split a numeric goal into evenly spaced milestones. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    start = float(data.get("start", 0))
    target = float(data["target"])
    count = int(data["milestones"])
    return [round(start + (target - start) * i / count, 2) for i in range(1, count + 1)]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
