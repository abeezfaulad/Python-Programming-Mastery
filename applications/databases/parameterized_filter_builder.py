"""Build a safe SQL WHERE clause using placeholders and separate values."""

from __future__ import annotations

import json
import re
from typing import Any


def run(data: dict[str, Any]) -> Any:
    allowed = set(data["allowed_columns"])
    clauses: list[str] = []
    values: list[Any] = []
    for key, value in data["filters"].items():
        if key not in allowed or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", key):
            raise ValueError("unapproved filter column")
        clauses.append(f'"{key}" = ?')
        values.append(value)
    return {"where": " AND ".join(clauses) if clauses else "1=1", "parameters": values}


def main() -> None:
    print(json.dumps(run(json.load(__import__("sys").stdin)), indent=2))


if __name__ == "__main__":
    main()
