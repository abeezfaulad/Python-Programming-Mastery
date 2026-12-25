"""Profile non-empty values in each CSV-like column. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    return {
        k: {"count": len(v), "unique": len(set(v)), "empty": sum(x == "" for x in v)}
        for k, v in data["columns"].items()
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
