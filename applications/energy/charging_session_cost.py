"""Calculate EV charging session energy and cost from meter readings. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the charging session cost workflow."""
    energy=max(0,float(data['end_kwh'])-float(data['start_kwh'])); return {'energy_kwh':energy,'cost':energy*float(data['price_per_kwh'])}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
