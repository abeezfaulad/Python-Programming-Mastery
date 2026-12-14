"""Estimate capacitor kVAr needed to improve power factor. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the power factor corrector workflow."""
    p=float(data['kw']); a=math.acos(min(1,max(-1,float(data['initial_pf'])))); b=math.acos(min(1,max(-1,float(data['target_pf'])))); return p*(math.tan(a)-math.tan(b))


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
