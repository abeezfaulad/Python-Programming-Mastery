"""Group HTTP status codes into response classes. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [
        {
            "status": int(s),
            "family": f"{int(s) // 100}xx" if 100 <= int(s) <= 599 else "invalid",
        }
        for s in data["statuses"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
