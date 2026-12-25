"""Calculate aspect ratios and classify common video formats. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the video aspect ratio report workflow."""
    return [
        {
            "name": x["name"],
            "ratio": round(float(x["width"]) / float(x["height"]), 4)
            if float(x["height"])
            else None,
            "format": "portrait"
            if float(x["width"]) < float(x["height"])
            else "landscape"
            if float(x["width"]) > float(x["height"])
            else "square",
        }
        for x in data["videos"]
    ]


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
