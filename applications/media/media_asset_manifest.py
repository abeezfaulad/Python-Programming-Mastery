"""Build a sorted manifest of media asset metadata. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the media asset manifest workflow."""
    return sorted(
        [
            {
                "name": x["name"],
                "extension": Path(x["name"]).suffix.lower(),
                "bytes": int(x["bytes"]),
            }
            for x in data["assets"]
        ],
        key=lambda x: x["name"].casefold(),
    )


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
