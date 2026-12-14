"""Calculate harvest loss percentage and lost mass. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the harvest loss estimator workflow."""
    harvest=float(data['harvested_kg']); expected=float(data['expected_kg']); lost=max(0,expected-harvest); return {'lost_kg':lost,'loss_percent':100*lost/expected if expected else 0}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
