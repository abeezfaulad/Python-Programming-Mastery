"""Calculate renewable share of total supplied energy. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the renewable mix report workflow."""
    total=sum(map(float,data['sources'].values())); renewable=sum(float(data['sources'].get(k,0)) for k in data['renewable_sources']); return {'renewable_percent':100*renewable/total if total else 0,'total_kwh':total}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
