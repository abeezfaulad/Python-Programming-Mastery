"""Calculate total distance and average leg length for a route. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the route distance summary workflow."""
    legs=list(map(float,data['leg_distances'])); return {'total_km':sum(legs),'average_leg_km':statistics.mean(legs) if legs else 0,'legs':len(legs)}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
