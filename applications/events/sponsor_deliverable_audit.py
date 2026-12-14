"""Check sponsor deliverables against completion evidence. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the sponsor deliverable audit workflow."""
    return [{'sponsor':x['sponsor'],'missing':[k for k in x['required'] if k not in x.get('completed',[])],'complete':set(x['required'])<=set(x.get('completed',[]))} for x in data['sponsors']]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
