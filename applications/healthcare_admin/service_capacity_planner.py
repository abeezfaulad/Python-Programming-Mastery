"""Estimate daily service capacity from staff count and average slot length. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the service capacity planner workflow."""
    return {k:int(float(v['staff'])*float(v['hours'])*60/float(v['slot_minutes'])) if float(v['slot_minutes'])>0 else 0 for k,v in data['services'].items()}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
