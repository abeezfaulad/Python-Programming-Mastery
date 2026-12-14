"""Summarize referral records by status and destination. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the referral status dashboard workflow."""
    return {'status':dict(Counter(x['status'] for x in data['referrals'])),'destination':dict(Counter(x['destination'] for x in data['referrals']))}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
