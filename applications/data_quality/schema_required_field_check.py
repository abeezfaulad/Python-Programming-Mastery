"""Check records for missing required fields. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the schema required field check workflow."""
    return [{'row':i,'missing':[k for k in data['required'] if k not in row or row[k] is None]} for i,row in enumerate(data['records']) if any(k not in row or row[k] is None for k in data['required'])]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
