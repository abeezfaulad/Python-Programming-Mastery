"""Build a manifest grouped by vehicle and delivery zone. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the dispatch manifest builder workflow."""
    groups=defaultdict(list)
        for x in data['orders']: groups[(x['vehicle'],x['zone'])].append(x['order_id'])
        return [{'vehicle':k[0],'zone':k[1],'orders':v} for k,v in sorted(groups.items())]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
