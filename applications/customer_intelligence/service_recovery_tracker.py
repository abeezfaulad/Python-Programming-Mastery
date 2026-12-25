"""service recovery tracker: a command-line utility for customer intelligence."""

from __future__ import annotations


def run(data):
    """Compare keyed snapshots and report added, removed, and changed values."""
    before = data.get("before", {})
    after = data.get("after", {})
    common = before.keys() & after.keys()
    return {
        "added": sorted(after.keys() - before.keys()),
        "removed": sorted(before.keys() - after.keys()),
        "changed": {
            k: {"old": before[k], "new": after[k]}
            for k in sorted(common)
            if before[k] != after[k]
        },
    }


def main() -> None:
    import json
    import sys

    payload = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    print(json.dumps(run(payload), indent=2, default=str))


if __name__ == "__main__":
    main()
