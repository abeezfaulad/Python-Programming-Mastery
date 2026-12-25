"""safe child path utility; Python 3.11+, standard library only."""

from __future__ import annotations


def safe_child_path(root: str, child: str):
    """Perform safe child path with explicit validation where needed."""
    from pathlib import Path

    base = Path(root).resolve()
    candidate = (base / child).resolve()
    if candidate != base and base not in candidate.parents:
        raise ValueError("child path escapes the root")
    return candidate


if __name__ == "__main__":
    print(safe_child_path(".", "docs/guide.md"))
