"""base64 decode text utility; Python 3.11+, standard library only."""

from __future__ import annotations


def base64_decode_text(encoded: str):
    """Perform base64 decode text with explicit validation where needed."""
    import base64

    try:
        return base64.b64decode(encoded, validate=True).decode("utf-8")
    except (ValueError, UnicodeDecodeError) as exc:
        raise ValueError("invalid base64 UTF-8 text") from exc


if __name__ == "__main__":
    print(base64_decode_text("UHl0aG9u"))
