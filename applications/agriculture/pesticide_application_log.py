"""Create a chronological application log and validate dosage ceilings. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the pesticide application log workflow."""
    return [{'field':x['field'],'date':x['date'],'dose':float(x['dose']),'within_limit':float(x['dose'])<=float(data['max_dose'])} for x in sorted(data['applications'],key=lambda x:x['date'])]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
