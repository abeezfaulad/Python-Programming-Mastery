"""Estimate runtime from usable battery energy and average load. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the battery runtime estimator workflow."""
    usable=float(data['capacity_wh'])*float(data.get('usable_fraction',0.8)); load=float(data['load_w']); return usable/load if load>0 else None


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
