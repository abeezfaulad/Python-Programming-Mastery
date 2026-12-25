"""Validate a conservative SQL identifier without interpolating values. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import re
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return {
        "identifier": data["identifier"],
        "valid": bool(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{0,62}", data["identifier"])),
    }


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
