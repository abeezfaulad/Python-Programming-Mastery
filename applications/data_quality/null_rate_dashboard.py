"""Calculate null rates for named fields. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the null rate dashboard workflow."""
    return {k:100*sum(x.get(k) is None for x in data['records'])/len(data['records']) if data['records'] else 0 for k in data['fields']}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
