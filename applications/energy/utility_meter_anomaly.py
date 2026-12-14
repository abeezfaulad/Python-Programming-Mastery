"""Flag meter readings with unusually large changes from previous readings. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the utility meter anomaly workflow."""
    v=list(map(float,data['readings'])); limit=float(data.get('max_change_percent',50)); return [{'index':i,'change_percent':100*(v[i]-v[i-1])/v[i-1] if v[i-1] else None} for i in range(1,len(v)) if v[i-1] and abs(100*(v[i]-v[i-1])/v[i-1])>limit]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
