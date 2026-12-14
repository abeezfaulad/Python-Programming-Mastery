"""Check dataset split sizes and identifier overlap. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the dataset split auditor workflow."""
    sets={k:set(v) for k,v in data['splits'].items()}; overlaps={f'{a}:{b}':sorted(sets[a]&sets[b]) for i,a in enumerate(sets) for b in list(sets)[i+1:]}; return {'sizes':{k:len(v) for k,v in sets.items()},'overlaps':{k:v for k,v in overlaps.items() if v}}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
