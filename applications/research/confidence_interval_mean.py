"""Calculate a normal-approximation confidence interval for a sample mean. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the confidence interval mean workflow."""
    v=list(map(float,data['values'])); z=float(data.get('z',1.96)); mean=statistics.mean(v) if v else None; margin=z*statistics.stdev(v)/math.sqrt(len(v)) if len(v)>1 else None; return {'mean':mean,'lower':mean-margin if margin is not None else None,'upper':mean+margin if margin is not None else None}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
