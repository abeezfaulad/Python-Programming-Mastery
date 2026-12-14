"""Calculate cart abandonment rates by acquisition channel. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the cart abandonment report workflow."""
    groups=defaultdict(lambda:[0,0])
        for x in data['sessions']: groups[x['channel']][0]+=1; groups[x['channel']][1]+=bool(x.get('purchased'))
        return {k:{'sessions':v[0],'purchases':v[1],'abandonment_percent':100*(v[0]-v[1])/v[0] if v[0] else 0} for k,v in groups.items()}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
