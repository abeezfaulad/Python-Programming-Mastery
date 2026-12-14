"""Score product listings for required catalog fields. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the product catalog completeness workflow."""
    fields=data.get('required_fields',['title','description','price','sku','image']); return [{'sku':x.get('sku'),'missing':[f for f in fields if not x.get(f)],'completeness_percent':100*sum(bool(x.get(f)) for f in fields)/len(fields)} for x in data['products']]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
