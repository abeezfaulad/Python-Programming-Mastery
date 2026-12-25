"""find empty files utility; Python 3.11+, standard library only."""

from __future__ import annotations


def find_empty_files(root: str):
    """Perform find empty files with explicit validation where needed."""
    from pathlib import Path

    path = Path(root)
    if not path.is_dir():
        raise ValueError("root must be a directory")
    return sorted(
        str(file)
        for file in path.rglob("*")
        if file.is_file() and file.stat().st_size == 0
    )


if __name__ == "__main__":
    print(find_empty_files("."))
