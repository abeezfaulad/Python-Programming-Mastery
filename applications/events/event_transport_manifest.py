"""Group event transport bookings by departure and route. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the event transport manifest workflow."""
    groups=defaultdict(int)
        for x in data['bookings']: groups[(x['departure'],x['route'])]+=int(x['passengers'])
        return [{'departure':k[0],'route':k[1],'passengers':v} for k,v in sorted(groups.items())]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
