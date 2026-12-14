"""Allocate candidates to seats in supplied rooms without exceeding capacity. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the exam seating allocator workflow."""
    seats=[(r['room'],n) for r in data['rooms'] for n in range(int(r['capacity']))]; return [{'candidate':c,'room':seats[i][0],'seat':seats[i][1]+1} for i,c in enumerate(data['candidates'][:len(seats)])]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
