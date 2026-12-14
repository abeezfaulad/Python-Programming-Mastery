"""Sort event agenda entries by start time and flag overlaps. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the event run of show workflow."""
    items=sorted(data['agenda'],key=lambda x:x['start']); out=[]
        for i,x in enumerate(items): out.append({**x,'overlaps_previous':i>0 and x['start']<items[i-1]['end']})
        return out


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
