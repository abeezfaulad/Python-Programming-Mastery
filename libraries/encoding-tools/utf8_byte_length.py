"""utf8 byte length utility; Python 3.11+, standard library only."""

from __future__ import annotations


def utf8_byte_length(text: str):
    """Perform utf8 byte length with explicit validation where needed."""
    return len(text.encode("utf-8"))


if __name__ == "__main__":
    print(utf8_byte_length("café"))
