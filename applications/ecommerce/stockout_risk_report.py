"""Estimate days of stock remaining and flag imminent stockouts. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the stockout risk report workflow."""
    return [{'sku':x['sku'],'days_remaining':float(x['stock'])/float(x['daily_sales']) if float(x['daily_sales'])>0 else None,'risk':float(x['daily_sales'])>0 and float(x['stock'])/float(x['daily_sales'])<=int(data.get('warning_days',7))} for x in data['items']]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
