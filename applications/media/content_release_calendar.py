"""Sort media releases and flag same-day scheduling collisions. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the content release calendar workflow."""
    items=sorted(data['releases'],key=lambda x:(x['date'],x.get('channel',''))); counts=Counter(x['date'] for x in items); return [{'title':x['title'],'date':x['date'],'collision':counts[x['date']]>1} for x in items]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
