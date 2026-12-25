"""dict invert utility; Python 3.11+, standard library only."""

from __future__ import annotations


def dict_invert(mapping: dict):
    """Perform dict invert with explicit validation where needed."""
    result = {}
    for key, value in mapping.items():
        result.setdefault(value, []).append(key)
    return result


if __name__ == "__main__":
    print(dict_invert({"x": 1, "y": 2, "z": 1}))
