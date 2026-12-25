"""Validate numeric fields against configured inclusive bounds."""


def run(data: dict) -> list[dict]:
    """Return records whose configured numeric fields fall outside their bounds."""
    results = []
    for row_index, row in enumerate(data["records"]):
        for field, (lower, upper) in data["ranges"].items():
            if field not in row:
                continue
            value = float(row[field])
            if not float(lower) <= value <= float(upper):
                results.append({"row": row_index, "field": field, "value": row[field]})
    return results


def main() -> None:
    import json
    import sys

    print(json.dumps(run(json.load(sys.stdin)), indent=2, default=str))


if __name__ == "__main__":
    main()
