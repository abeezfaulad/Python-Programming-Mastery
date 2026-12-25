"""Assign jobs greedily to the least-loaded worker. Accepts one JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    workers = {name: [] for name in data["workers"]}
    loads = {name: 0.0 for name in workers}
    for job in sorted(data["jobs"], key=lambda x: float(x["duration"]), reverse=True):
        worker = min(loads, key=loads.get)
        workers[worker].append(job["name"])
        loads[worker] += float(job["duration"])
    return {k: {"jobs": v, "load": loads[k]} for k, v in workers.items()}


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
