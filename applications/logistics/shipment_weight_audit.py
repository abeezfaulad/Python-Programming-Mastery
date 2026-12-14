"""Flag shipments exceeding vehicle payload capacity. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the shipment weight audit workflow."""
    return [{'shipment':x['id'],'weight':float(x['weight']),'over_capacity':float(x['weight'])>float(data['capacity'])} for x in data['shipments']]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
