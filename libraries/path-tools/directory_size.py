"""directory size utility; Python 3.11+, standard library only."""

from __future__ import annotations


def directory_size(root: str):
    """Perform directory size with explicit validation where needed."""
    from pathlib import Path

    path = Path(root)
    if not path.exists() or not path.is_dir():
        raise ValueError("root must be an existing directory")
    return sum(
        file.stat().st_size
        for file in path.rglob("*")
        if file.is_file() and not file.is_symlink()
    )


if __name__ == "__main__":
    print(directory_size("."))
