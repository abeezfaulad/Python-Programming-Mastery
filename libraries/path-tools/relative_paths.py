"""relative paths utility; Python 3.11+, standard library only."""

from __future__ import annotations


def relative_paths(root: str):
    """Perform relative paths with explicit validation where needed."""
    from pathlib import Path

    base = Path(root).resolve()
    if not base.is_dir():
        raise ValueError("root must be a directory")
    return sorted(
        file.relative_to(base).as_posix() for file in base.rglob("*") if file.is_file()
    )


if __name__ == "__main__":
    print(relative_paths("."))
