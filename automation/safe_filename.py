"""Normalize labels into conservative portable filename stems."""

import re
import unicodedata


def safe_filename(label: str, fallback: str = "untitled") -> str:
    """Return a lowercase ASCII filename stem without path separators."""
    normalized = unicodedata.normalize("NFKD", label).encode("ascii", "ignore").decode()
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", normalized).strip(" .-_").lower()
    cleaned = re.sub(r"-+", "-", cleaned)
    return cleaned or fallback


if __name__ == "__main__":
    print(safe_filename("Quarterly Report: Q4 / 2026"))
