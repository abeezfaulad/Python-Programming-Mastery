"""Generate upcoming care dates for plants by task interval. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from datetime import date, timedelta
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    today = date.fromisoformat(data.get("today", date.today().isoformat()))
    return [
        {
            "plant": p["name"],
            "task": p["task"],
            "next_date": (
                today + timedelta(days=max(1, int(p["interval_days"])))
            ).isoformat(),
        }
        for p in data["plants"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
