"""duplicate file hashes utility; Python 3.11+, standard library only."""

from __future__ import annotations


def duplicate_file_hashes(root: str):
    """Perform duplicate file hashes with explicit validation where needed."""
    import hashlib
    from pathlib import Path

    path = Path(root)
    if not path.is_dir():
        raise ValueError("root must be a directory")
    groups = {}
    for file in path.rglob("*"):
        if file.is_file() and not file.is_symlink():
            digest = hashlib.sha256(file.read_bytes()).hexdigest()
            groups.setdefault(digest, []).append(str(file))
    return [sorted(names) for names in groups.values() if len(names) > 1]


if __name__ == "__main__":
    print(duplicate_file_hashes("."))
