"""Read JSON Lines objects and identify malformed line numbers.

Run this module directly to see a small example.
"""

import json


def read_jsonl(path):
    records = []
    with open(path, encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(f"invalid JSON on line {line_number}") from error
            if not isinstance(record, dict):
                raise ValueError(f"line {line_number} must contain a JSON object")
            records.append(record)
    return records


if __name__ == "__main__":
    print(read_jsonl("events.jsonl"))
