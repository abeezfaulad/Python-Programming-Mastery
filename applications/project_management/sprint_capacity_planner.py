"""Calculate available sprint capacity from team member hours and focus factors. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return sum(
        float(x["hours"])
        / float(data.get("hours_per_point", 6))
        * float(x.get("focus_factor", 1))
        for x in data["team"]
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
