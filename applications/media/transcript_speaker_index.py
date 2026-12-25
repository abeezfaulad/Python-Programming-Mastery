"""Index transcript segments by speaker. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from collections import defaultdict
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the transcript speaker index workflow."""
    groups = defaultdict(list)
    for x in data["segments"]:
        groups[x["speaker"]].append(x["text"])
    return dict(groups)


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
