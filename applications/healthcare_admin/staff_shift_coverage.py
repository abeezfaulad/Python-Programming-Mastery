"""Compare clinic shift staffing with required role coverage. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the staff shift coverage workflow."""
    counts = Counter((x["shift"], x["role"]) for x in data["staff"])
    return [
        {
            "shift": s,
            "role": r,
            "actual": counts[(s, r)],
            "required": n,
            "gap": max(0, n - counts[(s, r)]),
        }
        for (s, r), n in data["requirements"].items()
    ]


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
