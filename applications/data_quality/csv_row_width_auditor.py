"""Check CSV-like rows for inconsistent column counts. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the csv row width auditor workflow."""
    width=int(data['expected_columns']); return [{'row':i,'actual':len(row)} for i,row in enumerate(data['rows']) if len(row)!=width]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
