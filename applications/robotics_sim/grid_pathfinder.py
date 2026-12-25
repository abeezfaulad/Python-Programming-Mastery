"""Find a shortest path on a four-neighbor grid using breadth-first search. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import deque
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    start = tuple(data["start"])
    goal = tuple(data["goal"])
    blocked = {tuple(x) for x in data["blocked"]}
    q = deque([(start, [start])])
    seen = {start}
    while q:
        p, path = q.popleft()
        if p == goal:
            return [list(x) for x in path]
        for nxt in (
            (p[0] + 1, p[1]),
            (p[0] - 1, p[1]),
            (p[0], p[1] + 1),
            (p[0], p[1] - 1),
        ):
            if (
                0 <= nxt[0] < int(data["rows"])
                and 0 <= nxt[1] < int(data["cols"])
                and nxt not in blocked
                and nxt not in seen
            ):
                seen.add(nxt)
                q.append((nxt, path + [nxt]))
    return None


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
