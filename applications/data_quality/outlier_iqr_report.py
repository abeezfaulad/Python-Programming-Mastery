"""Identify numeric outliers beyond configurable IQR fences. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the outlier iqr report workflow."""
    v=sorted(map(float,data['values']));
        if len(v)<4: return []
        q1=statistics.median(v[:len(v)//2]); q3=statistics.median(v[(len(v)+1)//2:]); spread=q3-q1; lo=q1-float(data.get('factor',1.5))*spread; hi=q3+float(data.get('factor',1.5))*spread; return [x for x in v if x<lo or x>hi]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
