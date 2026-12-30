"""Basic 2D matrix math operations (add, multiply, transpose)."""

from __future__ import annotations

Matrix = list[list[float]]


def _validate_matrix(m: Matrix) -> tuple[int, int]:
    if not m or not m[0]:
        raise ValueError("Matrix cannot be empty.")
    cols = len(m[0])
    if any(len(row) != cols for row in m):
        raise ValueError("All rows in a matrix must have the same length.")
    return len(m), cols


def transpose(m: Matrix) -> Matrix:
    """Return the transpose of matrix `m`."""
    rows, cols = _validate_matrix(m)
    return [[m[r][c] for r in range(rows)] for c in range(cols)]


def add_matrices(a: Matrix, b: Matrix) -> Matrix:
    """Add two matrices of identical dimensions."""
    ra, ca = _validate_matrix(a)
    rb, cb = _validate_matrix(b)
    if (ra, ca) != (rb, cb):
        raise ValueError("Matrices must have identical dimensions to add.")
    return [[a[r][c] + b[r][c] for c in range(ca)] for r in range(ra)]


def multiply_matrices(a: Matrix, b: Matrix) -> Matrix:
    """Multiply two compatible matrices A (m x n) and B (n x p)."""
    ra, ca = _validate_matrix(a)
    rb, cb = _validate_matrix(b)
    if ca != rb:
        raise ValueError(f"Incompatible shapes ({ra}x{ca}) and ({rb}x{cb}) for multiplication.")
    return [
        [sum(a[i][k] * b[k][j] for k in range(ca)) for j in range(cb)]
        for i in range(ra)
    ]


def format_matrix(m: Matrix) -> str:
    """Format a matrix neatly for terminal display."""
    return "\n".join("  ".join(f"{val:g}" for val in row) for row in m)


if __name__ == "__main__":
    left: Matrix = [[1, 2], [3, 4]]
    right: Matrix = [[5, 6], [7, 8]]
    print("A + B:\n" + format_matrix(add_matrices(left, right)))
    print("\nA * B:\n" + format_matrix(multiply_matrices(left, right)))
    print("\nA^T:\n" + format_matrix(transpose(left)))
