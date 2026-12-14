"""Find duplicate records using a composite key. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the duplicate record detector workflow."""
    groups=defaultdict(list)
        for i,row in enumerate(data['records']): groups(tuple(row.get(k) for k in data['key_fields'])).append(i)
        return [v for v in groups.values() if len(v)>1]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
