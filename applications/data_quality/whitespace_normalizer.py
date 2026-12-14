"""Trim and collapse whitespace in selected string fields. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the whitespace normalizer workflow."""
    return [{**x,**{k:re.sub(r'\s+',' ',x[k]).strip() for k in data['fields'] if isinstance(x.get(k),str)}} for x in data['records']]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
