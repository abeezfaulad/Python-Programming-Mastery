"""Calculate total file size below a directory.

Run this module directly to see a small example.
"""

from pathlib import Path


def directory_size(directory):
    root = Path(directory)
    if not root.is_dir():
        raise NotADirectoryError(root)
    return sum(path.stat().st_size for path in root.rglob("*") if path.is_file())


if __name__ == "__main__":
    print(directory_size("."))
