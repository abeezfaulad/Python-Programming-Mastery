"""Identify fleet vehicles due for maintenance by mileage or date. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the fleet maintenance due workflow."""
    today=date.fromisoformat(data.get('today',date.today().isoformat())); return [x['vehicle'] for x in data['vehicles'] if int(x['current_km'])>=int(x['service_due_km']) or date.fromisoformat(x['service_due_date'])<=today]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
