"""Calculate outstanding invoice balances and overdue flags. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the clinic invoice balance workflow."""
    today=date.fromisoformat(data.get('today',date.today().isoformat())); return [{'invoice':x['id'],'balance':max(0,float(x['total'])-float(x['paid'])),'overdue':date.fromisoformat(x['due'])<today and float(x['paid'])<float(x['total'])} for x in data['invoices']]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
