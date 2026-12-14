"""Find date fields that do not match an expected ISO date format. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the date format auditor workflow."""
    bad=[]
        for i,row in enumerate(data['records']):
            for k in data['date_fields']:
                try: date.fromisoformat(row[k])
                except (KeyError,ValueError,TypeError): bad.append({'row':i,'field':k})
        return bad


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
