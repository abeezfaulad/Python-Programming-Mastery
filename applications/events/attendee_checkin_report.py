"""Summarize attendee check-ins by ticket type. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the attendee checkin report workflow."""
    return {'checked_in':sum(bool(x.get('checked_in')) for x in data['attendees']),'by_type':dict(Counter(x['ticket_type'] for x in data['attendees'] if x.get('checked_in')))}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
