"""Profile unique values and frequencies for categorical columns. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the categorical value profiler workflow."""
    return {
        k: {
            "unique_count": len(set(str(x.get(k)) for x in data["records"])),
            "frequencies": dict(Counter(str(x.get(k)) for x in data["records"])),
        }
        for k in data["columns"]
    }


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
