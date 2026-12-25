"""Build a tag-to-note index from note records. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import defaultdict
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    index = defaultdict(list)
    for x in data["notes"]:
        for tag in x.get("tags", []):
            index[tag].append(x["id"])
    return dict(index)


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
