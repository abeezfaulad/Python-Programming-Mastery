"""Calculate reading completion percentage and remaining pages.

Run this module directly to see a small example.
"""


def progress(total_pages, pages_read):
    if total_pages <= 0 or not 0 <= pages_read <= total_pages:
        raise ValueError("require 0 <= pages_read <= total_pages and total_pages > 0")
    return {
        "percent": round(pages_read / total_pages * 100, 1),
        "remaining_pages": total_pages - pages_read,
    }


if __name__ == "__main__":
    print(progress(320, 128))
