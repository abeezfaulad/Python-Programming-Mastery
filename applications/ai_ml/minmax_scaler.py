"""Scale numeric values to the zero-to-one interval. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    v = list(map(float, data["values"]))
    lo = min(v) if v else 0
    hi = max(v) if v else 0
    return [(x - lo) / (hi - lo) if hi != lo else 0.0 for x in v]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
