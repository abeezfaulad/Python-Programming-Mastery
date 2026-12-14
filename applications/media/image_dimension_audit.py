"""Flag image assets outside configured dimension constraints. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the image dimension audit workflow."""
    return [x['name'] for x in data['images'] if int(x['width'])<int(data.get('min_width',1)) or int(x['height'])<int(data.get('min_height',1))]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
