"""Convert a six-digit hexadecimal color to RGB channels. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import re
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    s = data["hex"].lstrip("#")
    return (
        tuple(int(s[i : i + 2], 16) for i in (0, 2, 4))
        if re.fullmatch(r"[0-9a-fA-F]{6}", s)
        else (_ for _ in ()).throw(ValueError("expected six hex digits"))
    )


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
