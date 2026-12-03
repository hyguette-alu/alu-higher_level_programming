#!/usr/bin/python3
"""Unittest for max_integer([..])"""
import unittest
max_integer = __import__('6-max_integer').max_integer


class TestMaxInteger(unittest.TestCase):
    """Test cases for the max_integer function."""

    def test_ordered_list(self):
        self.assertEqual(max_integer([1, 2, 3, 4]), 4)

    def test_unordered_list(self):
        self.assertEqual(max_integer([1, 3, 4, 2]), 4)

    def test_max_at_beginning(self):
        self.assertEqual(max_integer([9, 3, 4, 2]), 9)

    def test_empty_list(self):
        self.assertIsNone(max_integer([]))

    def test_no_args(self):
        self.assertIsNone(max_integer())

    def test_single_element(self):
        self.assertEqual(max_integer([7]), 7)

    def test_negative_numbers(self):
        self.assertEqual(max_integer([-10, -3, -25, -1]), -1)

    def test_mixed_numbers(self):
        self.assertEqual(max_integer([-5, 0, 12, -2]), 12)

    def test_duplicate_max(self):
        self.assertEqual(max_integer([4, 4, 2, 4]), 4)

    def test_floats(self):
        self.assertEqual(max_integer([1.5, 2.7, 2.6]), 2.7)

    def test_strings(self):
        self.assertEqual(max_integer(["apple", "zebra", "mango"]), "zebra")

    def test_single_string(self):
        self.assertEqual(max_integer("hello"), "o")


if __name__ == "__main__":
    unittest.main()
