"""Estimate daily solar energy yield from capacity, sun hours, and system efficiency. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the solar daily yield estimator workflow."""
    return float(data['capacity_kw'])*float(data['sun_hours'])*float(data.get('efficiency',0.8))


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
