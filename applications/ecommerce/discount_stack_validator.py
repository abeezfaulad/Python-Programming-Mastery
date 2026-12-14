"""Validate discount combinations against stackability and maximum discount policy. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the discount stack validator workflow."""
    discounts=data['discounts']; total=1-math.prod(1-float(x['percent'])/100 for x in discounts); return {'combined_percent':100*total,'allowed':(all(x.get('stackable',False) for x in discounts) or len(discounts)<=1) and 100*total<=float(data.get('max_percent',100))}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
