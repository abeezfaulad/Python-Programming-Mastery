"""Build a points table from match outcomes. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import defaultdict
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    table = defaultdict(
        lambda: {"played": 0, "won": 0, "drawn": 0, "lost": 0, "points": 0}
    )
    for m in data["matches"]:
        a, b = m["home"], m["away"]
        x, y = int(m["home_score"]), int(m["away_score"])
        for t in (a, b):
            table[t]["played"] += 1
        if x > y:
            table[a]["won"] += 1
            table[b]["lost"] += 1
            table[a]["points"] += 3
        elif x < y:
            table[b]["won"] += 1
            table[a]["lost"] += 1
            table[b]["points"] += 3
        else:
            table[a]["drawn"] += 1
            table[b]["drawn"] += 1
            table[a]["points"] += 1
            table[b]["points"] += 1
    return sorted(
        [{"team": k, **v} for k, v in table.items()],
        key=lambda x: (-x["points"], -x["won"], x["team"]),
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
