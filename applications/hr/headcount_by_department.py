"""Count employees by department and employment status. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        "departments": dict(Counter(x["department"] for x in data["employees"])),
        "statuses": dict(Counter(x["status"] for x in data["employees"])),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
