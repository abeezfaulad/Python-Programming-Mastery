"""Detect overlapping shifts for each employee. Accepts one JSON object on standard input."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import random
import re
import statistics
import textwrap
import unicodedata
from collections import Counter, defaultdict, deque
from datetime import date, datetime, timedelta
from typing import Any

def run(data: dict[str, Any]) -> Any:
    """Run the application using a JSON-compatible input mapping."""
    issues=[]; grouped=defaultdict(list)
        for s in data['shifts']: grouped[s['employee']].append((datetime.fromisoformat(s['start']),datetime.fromisoformat(s['end'])))
        for name,shifts in grouped.items():
            shifts.sort()
            for a,b in zip(shifts,shifts[1:]):
                if a[1]>b[0]: issues.append({'employee':name,'overlap_start':b[0].isoformat()})
        return issues


def main() -> None:
    print(json.dumps(run(json.load(__import__('sys').stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
