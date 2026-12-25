"""Calculate assigned work hours per resource. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import defaultdict
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    groups = defaultdict(float)
    for x in data["assignments"]:
        groups[x["resource"]] += float(x["hours"])
    return dict(groups)


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
