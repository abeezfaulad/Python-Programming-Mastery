"""recent files utility; Python 3.11+, standard library only."""

from __future__ import annotations


def recent_files(root: str, limit: int = 10):
    """Perform recent files with explicit validation where needed."""
    from pathlib import Path

    if limit < 0:
        raise ValueError("limit must be non-negative")
    base = Path(root)
    if not base.is_dir():
        raise ValueError("root must be a directory")
    files = (file for file in base.rglob("*") if file.is_file())
    return sorted(files, key=lambda file: file.stat().st_mtime, reverse=True)[:limit]


if __name__ == "__main__":
    print(recent_files(".", 5))
