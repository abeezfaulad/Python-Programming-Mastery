"""Calculate maintenance due status from operating hours."""

from __future__ import annotations


def run(data):
    """Return the highest scoring records with stable tie-breaking."""
    field = data.get("field", "score")
    limit = int(data.get("limit", 5))
    if limit < 0:
        raise ValueError("limit cannot be negative")
    rows = sorted(
        data.get("records", []),
        key=lambda r: (-float(r.get(field, 0)), str(r.get("id", ""))),
    )
    return {"top": rows[:limit], "considered": len(rows)}


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
