"""Tests for the one-line ramen recipe entry."""

import unittest

from main import ENTRY


class TestEntry(unittest.TestCase):
    def test_at_most_200_chars(self):
        self.assertLessEqual(len(ENTRY), 200)

    def test_one_line(self):
        self.assertNotIn("\n", ENTRY)
        self.assertEqual(len(ENTRY.splitlines()), 1)

    def test_contains_timing(self):
        self.assertIn("20m", ENTRY)
        self.assertIn("2.5m", ENTRY)
        self.assertIn("6.5m", ENTRY)

    def test_contains_recipe_parts(self):
        for token in ("chicken stock", "soy", "miso", "ramen", "chashu", "egg"):
            self.assertIn(token, ENTRY)


if __name__ == "__main__":
    unittest.main()
