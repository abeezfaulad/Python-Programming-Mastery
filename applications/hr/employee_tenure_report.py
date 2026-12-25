"""Calculate employee tenure in completed days. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from datetime import date
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    today = date.fromisoformat(data.get("today", date.today().isoformat()))
    return [
        {
            "employee": x["name"],
            "days": (today - date.fromisoformat(x["start_date"])).days,
        }
        for x in data["employees"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
