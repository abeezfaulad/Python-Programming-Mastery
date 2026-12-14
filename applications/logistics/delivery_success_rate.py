"""Calculate successful delivery percentage by carrier. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the delivery success rate workflow."""
    groups=defaultdict(lambda:[0,0])
        for x in data['deliveries']: groups[x['carrier']][0]+=1; groups[x['carrier']][1]+=bool(x['delivered'])
        return {k:100*v[1]/v[0] if v[0] else 0 for k,v in groups.items()}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
