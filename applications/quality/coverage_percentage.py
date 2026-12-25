"""Calculate test coverage percentage from covered and total statements. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    covered = int(data["covered"])
    total = int(data["total"])
    return 100 * covered / total if total else 100.0


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
