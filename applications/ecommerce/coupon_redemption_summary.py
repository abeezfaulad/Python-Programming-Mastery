"""Summarize coupon usage and discount value. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the coupon redemption summary workflow."""
    groups=defaultdict(lambda:[0,0.0])
        for x in data['redemptions']: groups[x['coupon']][0]+=1; groups[x['coupon']][1]+=float(x['discount'])
        return {k:{'redemptions':v[0],'discount_total':v[1]} for k,v in groups.items()}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
