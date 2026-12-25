"""Evaluate polynomial coefficients in descending-power order. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    x = float(data["x"])
    return sum(
        float(c) * x ** (len(data["coefficients"]) - i - 1)
        for i, c in enumerate(data["coefficients"])
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
