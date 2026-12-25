"""Calculate a weighted KPI score with optional direction normalization. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    items = data["metrics"]
    den = sum(float(x["weight"]) for x in items)
    return (
        sum(
            (
                float(x["value"])
                if x.get("higher_is_better", True)
                else 100 - float(x["value"])
            )
            * float(x["weight"])
            for x in items
        )
        / den
        if den
        else None
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
