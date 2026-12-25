"""Calculate device uptime percentages from online and total minutes. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        k: 100 * float(v["online"]) / float(v["total"]) if float(v["total"]) else 0
        for k, v in data["devices"].items()
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
