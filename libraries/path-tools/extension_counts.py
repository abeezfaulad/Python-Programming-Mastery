"""extension counts utility; Python 3.11+, standard library only."""

from __future__ import annotations


def extension_counts(root: str):
    """Perform extension counts with explicit validation where needed."""
    from collections import Counter
    from pathlib import Path

    path = Path(root)
    if not path.is_dir():
        raise ValueError("root must be a directory")
    return dict(
        sorted(
            Counter(
                file.suffix.lower() or "[no extension]"
                for file in path.rglob("*")
                if file.is_file()
            ).items()
        )
    )


if __name__ == "__main__":
    print(extension_counts("."))
