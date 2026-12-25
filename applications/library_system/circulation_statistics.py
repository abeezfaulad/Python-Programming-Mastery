"""Summarize circulation counts by category and month. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        "categories": dict(Counter(x["category"] for x in data["loans"])),
        "months": dict(Counter(x["date"][:7] for x in data["loans"])),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
