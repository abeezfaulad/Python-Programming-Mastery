"""Compare crop yield per hectare across fields. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the field yield comparator workflow."""
    return sorted([{'field':x['field'],'yield_per_hectare':float(x['harvest_kg'])/float(x['area_hectares'])} for x in data['fields'] if float(x['area_hectares'])>0],key=lambda x:x['yield_per_hectare'],reverse=True)


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
