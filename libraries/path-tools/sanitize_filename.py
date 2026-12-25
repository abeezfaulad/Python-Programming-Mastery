"""sanitize filename utility; Python 3.11+, standard library only."""

from __future__ import annotations


def sanitize_filename(name: str):
    """Perform sanitize filename with explicit validation where needed."""
    import re
    from pathlib import PurePath

    if not name or name in {".", ".."}:
        raise ValueError("name must be a non-empty filename")
    leaf = PurePath(name).name
    clean = re.sub(r"[^A-Za-z0-9._-]+", "_", leaf).strip("._")
    if not clean:
        raise ValueError("filename contains no safe characters")
    return clean


if __name__ == "__main__":
    print(sanitize_filename("Quarterly report (final).pdf"))
