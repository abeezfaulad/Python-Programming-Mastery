"""hex encode utility; Python 3.11+, standard library only."""

from __future__ import annotations


def hex_encode(data: bytes):
    """Perform hex encode with explicit validation where needed."""
    return data.hex()


if __name__ == "__main__":
    print(hex_encode(b"hello"))
