"""Count file extensions in a collection of paths."""

from collections import Counter
from collections.abc import Iterable
from pathlib import Path


def count_extensions(paths: Iterable[str | Path]) -> dict[str, int]:
    """Return sorted extension counts; extensionless files use an empty key."""
    counts = Counter(Path(path).suffix.lower() for path in paths)
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    print(count_extensions(["notes.TXT", "image.png", "README"]))
