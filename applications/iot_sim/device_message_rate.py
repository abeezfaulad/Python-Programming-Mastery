"""Calculate messages per minute for each device. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    groups = Counter(x["device"] for x in data["messages"])
    minutes = float(data["minutes"])
    return {k: v / minutes for k, v in groups.items()} if minutes > 0 else {}


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
