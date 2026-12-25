"""Compare scheduled staff counts with target staffing by shift. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    counts = Counter(x["shift"] for x in data["roster"])
    return {
        k: {"scheduled": counts[k], "target": int(v), "gap": int(v) - counts[k]}
        for k, v in data["targets"].items()
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
