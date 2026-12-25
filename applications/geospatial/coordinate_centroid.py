"""Calculate the arithmetic centroid of latitude-longitude coordinates. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import statistics
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    p = data["points"]
    return (
        [statistics.mean(x[0] for x in p), statistics.mean(x[1] for x in p)]
        if p
        else None
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
