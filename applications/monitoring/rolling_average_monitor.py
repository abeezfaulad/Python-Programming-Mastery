"""Calculate rolling averages over a numeric metric stream. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import statistics
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v = list(map(float, data["values"]))
    w = max(1, int(data["window"]))
    return [statistics.mean(v[i : i + w]) for i in range(len(v) - w + 1)]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
