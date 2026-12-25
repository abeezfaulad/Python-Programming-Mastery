"""Split Markdown content at level-one headings. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import re
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    parts = re.split(r"(?m)(?=^# )", data["markdown"])
    return [p.strip() for p in parts if p.strip()]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
