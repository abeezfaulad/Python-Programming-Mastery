"""Report suffix and stem for supplied filenames. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import pathlib
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return [
        {
            "name": p,
            "stem": pathlib.Path(p).stem,
            "suffix": pathlib.Path(p).suffix.lower(),
        }
        for p in data["files"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
