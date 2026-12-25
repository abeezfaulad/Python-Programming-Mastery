"""Sort pantry items by expiry date and flag overdue items. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from datetime import date
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    today = date.fromisoformat(data.get("today", date.today().isoformat()))
    return sorted(
        [
            {
                "item": x["name"],
                "expiry": x["expiry"],
                "expired": date.fromisoformat(x["expiry"]) < today,
            }
            for x in data["items"]
        ],
        key=lambda x: x["expiry"],
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
