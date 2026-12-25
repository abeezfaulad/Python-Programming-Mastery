"""url encode component utility; Python 3.11+, standard library only."""

from __future__ import annotations


def url_encode_component(text: str):
    """Perform url encode component with explicit validation where needed."""
    from urllib.parse import quote

    return quote(text, safe="")


if __name__ == "__main__":
    print(url_encode_component("a query & value"))
