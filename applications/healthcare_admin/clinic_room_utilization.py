"""Calculate utilization percentage for clinic rooms. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the clinic room utilization workflow."""
    return {k:100*float(v['used_minutes'])/float(v['available_minutes']) if float(v['available_minutes']) else 0 for k,v in data['rooms'].items()}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
