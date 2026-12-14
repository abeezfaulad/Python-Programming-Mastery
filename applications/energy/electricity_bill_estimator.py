"""Estimate electricity charges from tiered consumption rates. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the electricity bill estimator workflow."""
    units=float(data['units']); total=0.0; lower=0.0
        for tier in data['tiers']:
            upper=float(tier['upto']); used=max(0,min(units,upper)-lower); total+=used*float(tier['rate']); lower=upper
            if units<=upper: break
        return round(total+float(data.get('fixed_charge',0)),2)


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
