"""Normalize colon, hyphen, or dotted MAC notation to lowercase colon form. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import re
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [
        ":".join(re.findall(r"[0-9a-fA-F]{2}", re.sub(r"[^0-9a-fA-F]", "", x))).lower()
        if len(re.sub(r"[^0-9a-fA-F]", "", x)) == 12
        else (_ for _ in ()).throw(ValueError(f"invalid MAC: {x}"))
        for x in data["addresses"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
