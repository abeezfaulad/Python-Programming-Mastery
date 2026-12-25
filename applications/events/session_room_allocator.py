"""Assign sessions to rooms based on room capacity. Run with a JSON object on standard input."""

from __future__ import annotations

import json
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Execute the session room allocator workflow."""
    rooms = sorted(data["rooms"], key=lambda x: int(x["capacity"]))
    out = []
    for session in sorted(data["sessions"], key=lambda x: int(x["attendees"])):
        room = next(
            (
                r
                for r in rooms
                if int(r["capacity"]) >= int(session["attendees"])
                and r["room"]
                not in [z["room"] for z in out if z["time"] == session["time"]]
            ),
            None,
        )
        out.append(
            {
                "session": session["name"],
                "time": session["time"],
                "room": room["room"] if room else None,
            }
        )
    return out


def main() -> None:
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
