"""Prioritize unfulfilled orders by promised dispatch date and priority. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the order fulfillment queue workflow."""
    return sorted([x for x in data['orders'] if x.get('status')!='fulfilled'],key=lambda x:(x['dispatch_by'],-int(x.get('priority',0))))


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
