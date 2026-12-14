"""Allocate shipment freight cost proportionally by weight. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the freight cost allocator workflow."""
    total=sum(float(x['weight']) for x in data['shipments']); cost=float(data['freight_cost']); return {x['id']:cost*float(x['weight'])/total if total else 0 for x in data['shipments']}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
