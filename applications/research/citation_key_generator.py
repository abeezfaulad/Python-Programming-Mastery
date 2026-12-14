"""Generate stable citation keys from author, year, and title. Run with a JSON object on standard input."""
from __future__ import annotations
import json, math, re, statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the citation key generator workflow."""
    return [re.sub(r'[^a-z0-9]','',x['author'].split()[-1].casefold())+str(x['year'])+''.join(w[0].lower() for w in re.findall(r'\w+',x['title'])[:3]) for x in data['references']]


def main() -> None:
    import sys
    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
