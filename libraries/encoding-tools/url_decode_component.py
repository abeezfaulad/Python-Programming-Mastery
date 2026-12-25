"""url decode component utility; Python 3.11+, standard library only."""

from __future__ import annotations


def url_decode_component(text: str):
    """Perform url decode component with explicit validation where needed."""
    from urllib.parse import unquote

    return unquote(text, encoding="utf-8", errors="strict")


if __name__ == "__main__":
    print(url_decode_component("a%20query%20%26%20value"))
