"""csv cell escape utility; Python 3.11+, standard library only."""

from __future__ import annotations


def csv_cell_escape(value: str):
    """Perform csv cell escape with explicit validation where needed."""
    import csv
    from io import StringIO

    buffer = StringIO(newline="")
    csv.writer(buffer, lineterminator="").writerow([value])
    return buffer.getvalue()


if __name__ == "__main__":
    print(csv_cell_escape('value, with "quotes"'))
