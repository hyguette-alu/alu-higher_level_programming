#!/usr/bin/python3
"""Provides a function to add two integers."""


def add_integer(a, b=98):
    """Return the integer sum of a and b after casting floats to ints."""
    if type(a) not in (int, float):
        raise TypeError("a must be an integer")
    if type(b) not in (int, float):
        raise TypeError("b must be an integer")
    return int(a) + int(b)
