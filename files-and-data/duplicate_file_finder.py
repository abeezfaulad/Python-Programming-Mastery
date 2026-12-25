"""Find duplicate files by SHA-256 while streaming file contents.

Run this module directly to see a small example.
"""

import hashlib
from pathlib import Path


def file_digest(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def find_duplicates(directory):
    groups = {}
    for path in Path(directory).rglob("*"):
        if path.is_file():
            groups.setdefault(file_digest(path), []).append(path)
    return [paths for paths in groups.values() if len(paths) > 1]


if __name__ == "__main__":
    print(find_duplicates("."))
