"""Compare experiment runs by metric and rank best results. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the experiment run comparator workflow."""
    metric=data['metric']; reverse=bool(data.get('higher_is_better',True)); return sorted([{'run':x['run'],'value':float(x['metrics'][metric])} for x in data['runs']],key=lambda x:x['value'],reverse=reverse)


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
