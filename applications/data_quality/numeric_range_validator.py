"""Validate numeric fields against configured inclusive bounds. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the numeric range validator workflow."""
    return [{'row':i,'field':k,'value':v} for i,row in enumerate(data['records']) for k,(lo,hi) in data['ranges'].items() if k in row and not float(lo)<=float(row[k])<=float(hi)]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
