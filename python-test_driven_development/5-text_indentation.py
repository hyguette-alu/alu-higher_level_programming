#!/usr/bin/python3
"""Provides a function that indents text after '.', '?', and ':'."""


def text_indentation(text):
    """Print text with two newlines after each '.', '?', and ':'."""
    if type(text) is not str:
        raise TypeError("text must be a string")

    i = 0
    length = len(text)
    while i < length and text[i] == " ":
        i += 1

    while i < length:
        print(text[i], end="")
        if text[i] in ".?:":
            print("\n")
            i += 1
            while i < length and text[i] == " ":
                i += 1
            continue
        i += 1
