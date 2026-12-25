"""hex decode utility; Python 3.11+, standard library only."""

from __future__ import annotations


def hex_decode(encoded: str):
    """Perform hex decode with explicit validation where needed."""
    try:
        return bytes.fromhex(encoded)
    except ValueError as exc:
        raise ValueError("invalid hexadecimal data") from exc


if __name__ == "__main__":
    print(hex_decode("68656c6c6f"))
