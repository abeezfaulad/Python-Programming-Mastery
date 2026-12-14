"""Generate crop task dates from planting date and day offsets. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the crop calendar scheduler workflow."""
    start=date.fromisoformat(data['planting_date']); return [{'task':x['task'],'date':(start+timedelta(days=int(x['days_after_planting']))).isoformat()} for x in data['tasks']]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
