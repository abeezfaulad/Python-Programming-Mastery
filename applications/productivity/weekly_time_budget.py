"""Summarize planned hours and remaining weekly capacity. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    used = sum(float(v) for v in data["activities"].values())
    capacity = float(data.get("weekly_hours", 168))
    return {
        "used": used,
        "remaining": capacity - used,
        "overcommitted": used > capacity,
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
