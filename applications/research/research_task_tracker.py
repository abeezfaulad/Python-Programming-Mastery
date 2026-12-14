"""Summarize research tasks by owner and status. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the research task tracker workflow."""
    return {'owners':dict(Counter(x['owner'] for x in data['tasks'])),'statuses':dict(Counter(x['status'] for x in data['tasks']))}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
