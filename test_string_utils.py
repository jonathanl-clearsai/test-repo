import unittest

from string_utils import normalize_whitespace


class NormalizeWhitespaceTest(unittest.TestCase):
    def test_trims_and_collapses_mixed_whitespace(self):
        self.assertEqual(normalize_whitespace("  a \n\n  b  "), "a b")

    def test_trims_leading_and_trailing_whitespace(self):
        self.assertEqual(normalize_whitespace("  hello world\t\n"), "hello world")

    def test_collapses_repeated_inner_spaces(self):
        self.assertEqual(normalize_whitespace("a    b   c"), "a b c")

    def test_collapses_tab(self):
        self.assertEqual(normalize_whitespace("a\tb"), "a b")

    def test_collapses_line_breaks(self):
        self.assertEqual(normalize_whitespace("a\nb"), "a b")
        self.assertEqual(normalize_whitespace("a\r\nb"), "a b")

    def test_collapses_non_breaking_spaces(self):
        self.assertEqual(normalize_whitespace("a  b"), "a b")

    def test_keeps_zero_width_space(self):
        self.assertEqual(normalize_whitespace(" a​b "), "a​b")

    def test_leaves_clean_string_unchanged(self):
        self.assertEqual(normalize_whitespace("a b"), "a b")

    def test_empty_string(self):
        self.assertEqual(normalize_whitespace(""), "")

    def test_whitespace_only_string(self):
        self.assertEqual(normalize_whitespace(" \t\r\n  "), "")

    def test_non_string_input_returns_empty_string(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertEqual(normalize_whitespace(value), "")


if __name__ == "__main__":
    unittest.main()
