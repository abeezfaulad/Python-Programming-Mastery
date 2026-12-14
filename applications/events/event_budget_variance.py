"""Compare event spending with budget by category. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the event budget variance workflow."""
    actual=defaultdict(float)
        for x in data['expenses']: actual[x['category']]+=float(x['amount'])
        return {k:{'budget':float(v),'actual':actual[k],'variance':actual[k]-float(v)} for k,v in data['budget'].items()}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
