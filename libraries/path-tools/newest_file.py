"""newest file utility; Python 3.11+, standard library only."""

from __future__ import annotations


def newest_file(root: str):
    """Perform newest file with explicit validation where needed."""
    from pathlib import Path

    path = Path(root)
    if not path.is_dir():
        raise ValueError("root must be a directory")
    files = [file for file in path.rglob("*") if file.is_file()]
    return max(files, key=lambda file: file.stat().st_mtime, default=None)


if __name__ == "__main__":
    print(newest_file("."))
