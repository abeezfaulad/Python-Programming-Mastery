"""Summarize supplied document metadata by file type and owner. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from collections import Counter
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        "types": dict(Counter(x["type"] for x in data["documents"])),
        "owners": dict(Counter(x["owner"] for x in data["documents"])),
        "total": len(data["documents"]),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
