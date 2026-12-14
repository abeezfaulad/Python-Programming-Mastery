"""Calculate missing-value counts and percentages per dataset column. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the missing data profile workflow."""
    rows=data['rows']; keys=set().union(*(x.keys() for x in rows)) if rows else set(); return {k:{'missing':sum(x.get(k) is None for x in rows),'percent':100*sum(x.get(k) is None for x in rows)/len(rows) if rows else 0} for k in sorted(keys)}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
