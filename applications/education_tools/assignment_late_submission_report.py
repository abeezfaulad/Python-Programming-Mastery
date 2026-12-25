"""Calculate assignment lateness in days for submitted work. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from datetime import date
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the assignment late submission report workflow."""
    return [
        {
            "student": x["student"],
            "days_late": max(
                0,
                (
                    date.fromisoformat(x["submitted"])
                    - date.fromisoformat(x["deadline"])
                ).days,
            ),
        }
        for x in data["submissions"]
    ]


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
