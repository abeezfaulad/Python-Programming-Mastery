"""base64 encode text utility; Python 3.11+, standard library only."""

from __future__ import annotations


def base64_encode_text(text: str):
    """Perform base64 encode text with explicit validation where needed."""
    import base64

    return base64.b64encode(text.encode("utf-8")).decode("ascii")


if __name__ == "__main__":
    print(base64_encode_text("Python ✓"))
