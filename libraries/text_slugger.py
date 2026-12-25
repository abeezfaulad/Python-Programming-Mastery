"""Create URL-friendly slugs from titles with Unicode normalization.

Run this module directly to see a small example.
"""

import re
import unicodedata


def slugify(title):
    normalized = (
        unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode().lower()
    )
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", normalized)).strip("-")


if __name__ == "__main__":
    print(slugify("Build Better Python Projects!"))
