"""Flag risky environment variable names without revealing values."""

from __future__ import annotations


def run(data):
    """Compute utilization and remaining capacity."""
    capacity = float(data.get("capacity", 0))
    used = float(data.get("used", 0))
    if capacity < 0 or used < 0:
        raise ValueError("values must be non-negative")
    return {
        "utilization_percent": used / capacity * 100 if capacity else None,
        "remaining": capacity - used,
        "over_capacity": used > capacity,
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
