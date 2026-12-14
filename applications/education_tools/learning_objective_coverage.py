"""Map assessment questions to learning objectives and identify uncovered objectives. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the learning objective coverage workflow."""
    covered={o for q in data['questions'] for o in q.get('objectives',[])}; return {'covered':sorted(covered),'uncovered':sorted(set(data['objectives'])-covered)}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
