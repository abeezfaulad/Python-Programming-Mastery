"""Split paired records reproducibly into train and test partitions. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import random
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    items = list(data["records"])
    random.Random(data.get("seed", 0)).shuffle(items)
    n = round(len(items) * float(data.get("test_fraction", 0.2)))
    return {"train": items[n:], "test": items[:n]}


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
