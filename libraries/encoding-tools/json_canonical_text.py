"""json canonical text utility; Python 3.11+, standard library only."""

from __future__ import annotations


def json_canonical_text(value):
    """Perform json canonical text with explicit validation where needed."""
    import json

    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    )


if __name__ == "__main__":
    print(json_canonical_text({"z": 1, "a": [True, None]}))
