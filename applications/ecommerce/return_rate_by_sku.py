"""Calculate product return rates from sold and returned quantities. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the return rate by sku workflow."""
    return {k:100*float(v['returned'])/float(v['sold']) if float(v['sold']) else 0 for k,v in data['products'].items()}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
