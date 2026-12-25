"""Split rows into bounded insert batches. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    rows = data["rows"]
    size = max(1, int(data.get("batch_size", 500)))
    return [rows[i : i + size] for i in range(0, len(rows), size)]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
