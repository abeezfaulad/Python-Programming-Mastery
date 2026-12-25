"""Calculate the duration between two SRT-style timestamps."""

import json
import re
import sys

_TIMESTAMP = re.compile(r"^(\d{2}):([0-5]\d):([0-5]\d)[,.](\d{3})$")


def _to_milliseconds(timestamp: str) -> int:
    """Parse HH:MM:SS,mmm or HH:MM:SS.mmm into milliseconds."""
    match = _TIMESTAMP.fullmatch(timestamp)
    if match is None:
        raise ValueError("timestamp must use HH:MM:SS,mmm or HH:MM:SS.mmm")

    hours, minutes, seconds, milliseconds = map(int, match.groups())
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + milliseconds


def run(data: dict[str, str]) -> int:
    """Return the non-negative duration between end and start timestamps."""
    start = _to_milliseconds(data["start"])
    end = _to_milliseconds(data["end"])
    if end < start:
        raise ValueError("end timestamp must not precede start timestamp")
    return end - start


def main() -> None:
    print(json.dumps(run(json.load(sys.stdin))))


if __name__ == "__main__":
    main()
