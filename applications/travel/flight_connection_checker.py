"""Check whether layover durations meet a minimum connection time. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from datetime import datetime
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    rows = sorted(data["flights"], key=lambda x: x["arrival"])
    return [
        {
            "from": a["flight"],
            "to": b["flight"],
            "layover_minutes": int(
                (
                    datetime.fromisoformat(b["departure"])
                    - datetime.fromisoformat(a["arrival"])
                ).total_seconds()
                / 60
            ),
            "valid": (
                datetime.fromisoformat(b["departure"])
                - datetime.fromisoformat(a["arrival"])
            ).total_seconds()
            / 60
            >= int(data["minimum_minutes"]),
        }
        for a, b in zip(rows, rows[1:])
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
