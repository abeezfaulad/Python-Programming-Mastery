"""Calculate the percentage of ordered units fulfilled. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    ordered = sum(int(x["ordered"]) for x in data["lines"])
    shipped = sum(min(int(x["ordered"]), int(x["shipped"])) for x in data["lines"])
    return 100 * shipped / ordered if ordered else 100.0


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
