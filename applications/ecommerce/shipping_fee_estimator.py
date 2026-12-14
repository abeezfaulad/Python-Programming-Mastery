"""Estimate shipping from base fee, weight, and distance bands. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the shipping fee estimator workflow."""
    return round(float(data['base_fee'])+float(data['weight_kg'])*float(data['per_kg'])+float(data['distance_km'])*float(data.get('per_km',0)),2)


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
