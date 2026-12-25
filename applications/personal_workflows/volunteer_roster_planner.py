"""Assign volunteer shifts while checking availability."""

from __future__ import annotations


def run(data):
    """Classify ISO due dates relative to a supplied date."""
    from datetime import date

    today = date.fromisoformat(data.get("today", date.today().isoformat()))
    out = {"overdue": [], "today": [], "upcoming": []}
    for row in data.get("records", []):
        due = date.fromisoformat(row["due_date"])
        key = "overdue" if due < today else "today" if due == today else "upcoming"
        out[key].append(row.get("id", str(due)))
    return out


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
