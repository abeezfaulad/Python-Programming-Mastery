"""Calculate energy use per unit of production by facility. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the energy intensity report workflow."""
    return {k:float(v['kwh'])/float(v['output']) if float(v['output']) else None for k,v in data['facilities'].items()}


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
