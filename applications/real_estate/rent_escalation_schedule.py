"""Project rent increases at a fixed annual escalation rate. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    rent = float(data["starting_rent"])
    rate = float(data["annual_percent"]) / 100
    return [
        {"year": i + 1, "rent": round(rent * (1 + rate) ** i, 2)}
        for i in range(int(data["years"]))
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
