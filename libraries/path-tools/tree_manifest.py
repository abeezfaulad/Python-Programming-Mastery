"""tree manifest utility; Python 3.11+, standard library only."""

from __future__ import annotations


def tree_manifest(root: str):
    """Perform tree manifest with explicit validation where needed."""
    from pathlib import Path

    base = Path(root).resolve()
    if not base.is_dir():
        raise ValueError("root must be a directory")
    return [
        {"path": file.relative_to(base).as_posix(), "bytes": file.stat().st_size}
        for file in sorted(base.rglob("*"))
        if file.is_file() and not file.is_symlink()
    ]


if __name__ == "__main__":
    print(tree_manifest("."))
