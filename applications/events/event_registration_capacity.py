"""Calculate registration availability and waitlist count. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the event registration capacity workflow."""
    capacity=int(data['capacity']); registered=len(data['registrations']); return {'registered':registered,'available':max(0,capacity-registered),'waitlist':max(0,registered-capacity)}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
