"""Flag clinic supplies below reorder level and calculate order quantity. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the medical inventory reorder workflow."""
    return [{'item':x['item'],'order_quantity':max(0,int(x['target'])-int(x['stock']))} for x in data['items'] if int(x['stock'])<=int(x['reorder_level'])]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
