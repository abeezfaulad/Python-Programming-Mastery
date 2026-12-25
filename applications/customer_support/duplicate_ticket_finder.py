"""Find tickets with identical normalized subject text. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import re
from collections import defaultdict
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    groups = defaultdict(list)
    for x in data["tickets"]:
        groups[re.sub(r"\W+", " ", x["subject"].casefold()).strip()].append(x["id"])
    return [v for v in groups.values() if len(v) > 1]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
