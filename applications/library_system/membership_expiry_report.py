"""List memberships that are expired or nearing expiry. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
from datetime import date
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    today = date.fromisoformat(data.get("today", date.today().isoformat()))
    return [
        {"member": x["member"], "expired": date.fromisoformat(x["expires"]) < today}
        for x in data["members"]
    ]


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
