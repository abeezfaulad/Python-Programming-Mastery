"""Summarize produce quantities by quality grade. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the produce grade distribution workflow."""
    return dict(
        Counter(
            {
                g: sum(float(x["quantity"]) for x in data["lots"] if x["grade"] == g)
                for g in {x["grade"] for x in data["lots"]}
            }
        )
    )


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
