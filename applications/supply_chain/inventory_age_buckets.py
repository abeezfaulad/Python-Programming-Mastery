"""Group stock lots into age buckets based on receipt dates. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from datetime import date
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    today = date.fromisoformat(data.get("today", date.today().isoformat()))
    buckets = Counter(
        "0-30"
        if (today - date.fromisoformat(x["received"])).days <= 30
        else "31-90"
        if (today - date.fromisoformat(x["received"])).days <= 90
        else "90+"
        for x in data["lots"]
    )
    return dict(buckets)


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
