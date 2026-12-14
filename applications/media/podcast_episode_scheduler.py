"""Generate planned podcast release dates at a weekly interval. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the podcast episode scheduler workflow."""
    start=date.fromisoformat(data['first_release']); return [{'episode':i+1,'release':(start+timedelta(weeks=i)).isoformat()} for i in range(int(data['episodes']))]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
