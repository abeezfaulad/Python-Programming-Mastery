"""Flag event tasks that are overdue or due soon. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from datetime import date
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the event task deadline report workflow."""
    today = date.fromisoformat(data.get("today", date.today().isoformat()))
    return [
        {
            "task": x["task"],
            "days_left": (date.fromisoformat(x["due"]) - today).days,
            "status": "overdue"
            if date.fromisoformat(x["due"]) < today
            else "due_soon"
            if (date.fromisoformat(x["due"]) - today).days <= int(data.get("window", 7))
            else "later",
        }
        for x in data["tasks"]
    ]


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
