"""Remove duplicate CSV-style records while preserving first occurrence."""

from collections.abc import Iterable


def deduplicate_rows(rows: Iterable[dict[str, str]], key: str) -> list[dict[str, str]]:
    """Keep the first row for each key value; raise if a row lacks the key."""
    seen = set()
    result = []
    for row in rows:
        if key not in row:
            raise KeyError(f"row is missing key: {key}")
        if row[key] not in seen:
            seen.add(row[key])
            result.append(dict(row))
    return result


if __name__ == "__main__":
    print(
        deduplicate_rows(
            [{"email": "a@example.com"}, {"email": "a@example.com"}], "email"
        )
    )
