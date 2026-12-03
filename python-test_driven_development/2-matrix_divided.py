#!/usr/bin/python3
"""Provides a function to divide all elements of a matrix."""


def matrix_divided(matrix, div):
    """Return a new matrix with all elements divided by div, rounded to 2 decimals."""
    err_msg = "matrix must be a matrix (list of lists) of integers/floats"
    if (not isinstance(matrix, list) or matrix == [] or
            not all(isinstance(row, list) and row != [] for row in matrix)):
        raise TypeError(err_msg)

    for row in matrix:
        if not all(type(el) in (int, float) for el in row):
            raise TypeError(err_msg)

    row_len = len(matrix[0])
    if not all(len(row) == row_len for row in matrix):
        raise TypeError("Each row of the matrix must have the same size")

    if type(div) not in (int, float):
        raise TypeError("div must be a number")

    if div == 0:
        raise ZeroDivisionError("division by zero")

    return [[round(el / div, 2) for el in row] for row in matrix]
