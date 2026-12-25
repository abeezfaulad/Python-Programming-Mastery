"""transpose matrix utility; Python 3.11+, standard library only."""

from __future__ import annotations


def transpose_matrix(matrix: list[list]):
    """Perform transpose matrix with explicit validation where needed."""
    if not matrix:
        return []
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError("matrix must be rectangular")
    return [list(column) for column in zip(*matrix)]


if __name__ == "__main__":
    print(transpose_matrix([[1, 2, 3], [4, 5, 6]]))
