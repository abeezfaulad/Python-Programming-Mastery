"""Generate a table of contents from Markdown ATX headings."""

import re


def heading_slug(title: str) -> str:
    """Convert a heading to a conservative lowercase anchor slug."""
    slug = re.sub(r"[^\w -]", "", title.lower()).strip().replace(" ", "-")
    return re.sub(r"-+", "-", slug)


def make_toc(markdown: str, max_level: int = 3) -> str:
    """Build indented links for headings up to max_level (1 through 6)."""
    if not 1 <= max_level <= 6:
        raise ValueError("max_level must be between 1 and 6")
    entries = []
    for line in markdown.splitlines():
        match = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if match and len(match.group(1)) <= max_level:
            level, title = len(match.group(1)), match.group(2)
            entries.append("  " * (level - 1) + f"- [{title}](#{heading_slug(title)})")
    return "\n".join(entries)


if __name__ == "__main__":
    print(make_toc("# Guide\n\n## Setup"))
