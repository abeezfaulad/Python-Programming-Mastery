"""Calculate product gross margin and margin percentage. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the product margin calculator workflow."""
    revenue=float(data['selling_price']); cost=float(data['unit_cost']); return {'margin':revenue-cost,'margin_percent':100*(revenue-cost)/revenue if revenue else None}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
