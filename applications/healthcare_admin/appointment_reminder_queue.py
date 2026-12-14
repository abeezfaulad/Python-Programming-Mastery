"""Select appointments requiring reminders within a configured time window. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the appointment reminder queue workflow."""
    now=datetime.fromisoformat(data['now']); horizon=now+timedelta(hours=float(data.get('hours',24))); return [x for x in data['appointments'] if now<=datetime.fromisoformat(x['start'])<=horizon and not x.get('reminded')]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
