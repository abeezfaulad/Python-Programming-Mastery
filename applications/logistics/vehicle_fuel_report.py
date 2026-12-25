"""Calculate fuel efficiency and trip fuel cost. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    distance = float(data["distance_km"])
    litres = float(data["litres"])
    return {
        "km_per_litre": distance / litres if litres else None,
        "fuel_cost": litres * float(data["price_per_litre"]),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
