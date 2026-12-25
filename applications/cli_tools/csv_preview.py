"""Return a limited preview of CSV text rows. Accepts a JSON object on standard input."""

from __future__ import annotations

import csv
import io
import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    rows = list(csv.reader(io.StringIO(data["csv"])))
    limit = max(0, int(data.get("limit", 10)))
    return {
        "header": rows[0] if rows else [],
        "rows": rows[1 : limit + 1] if rows else [],
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
