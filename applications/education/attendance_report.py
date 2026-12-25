"""Calculate attendance percentages by learner. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    return {
        name: round(100 * sum(bool(v) for v in days) / len(days), 1) if days else 0.0
        for name, days in data["records"].items()
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
