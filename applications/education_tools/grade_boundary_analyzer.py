"""Assign letter grades from configurable descending score boundaries. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the grade boundary analyzer workflow."""
    return [
        {
            "student": x["student"],
            "grade": next(
                (
                    g
                    for cutoff, g in sorted(
                        data["boundaries"].items(),
                        key=lambda x: float(x[0]),
                        reverse=True,
                    )
                    if float(x["score"]) >= float(cutoff)
                ),
                "F",
            ),
        }
        for x in data["scores"]
    ]


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
