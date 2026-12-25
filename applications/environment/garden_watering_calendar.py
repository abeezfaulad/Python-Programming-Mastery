"""Create a watering calendar from plant intervals. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
from datetime import date, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    today = date.fromisoformat(data.get("start", date.today().isoformat()))
    result = []
    for p in data["plants"]:
        interval = max(1, int(p["interval_days"]))
        result.append(
            {
                "plant": p["name"],
                "next_watering": (today + timedelta(days=interval)).isoformat(),
                "interval_days": interval,
            }
        )
    return result


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
