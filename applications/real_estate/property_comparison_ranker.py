"""Rank property listings by price per area unit. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return sorted(
        [
            {
                "name": x["name"],
                "price_per_sqft": float(x["price"]) / float(x["area_sqft"]),
            }
            for x in data["properties"]
            if float(x["area_sqft"]) > 0
        ],
        key=lambda x: x["price_per_sqft"],
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
