"""Calculate total farm input cost by category. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the farm input costing workflow."""
    groups=defaultdict(float)
        for x in data['inputs']: groups[x['category']]+=float(x['quantity'])*float(x['unit_cost'])
        return {'by_category':dict(groups),'total':sum(groups.values())}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
