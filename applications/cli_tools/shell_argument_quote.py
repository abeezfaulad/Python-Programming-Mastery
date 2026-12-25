"""Quote arguments for safe display as a shell command string. Accepts a JSON object on standard input."""

from __future__ import annotations

import json
import shlex
from typing import Any


def run(data: dict[str, Any]) -> Any:
    """Run this focused application."""
    return shlex.join(data["arguments"])


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
