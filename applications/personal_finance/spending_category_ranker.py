"""Rank spending categories by total amount. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    totals = Counter()
    for x in data["transactions"]:
        totals[x["category"]] += float(x["amount"])
    return totals.most_common()


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
