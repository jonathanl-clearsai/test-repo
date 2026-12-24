import unittest

from string_utils import normalize_whitespace, reverse_words, slugify, truncate_words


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


class SlugifyTest(unittest.TestCase):
    def test_lowercases_and_joins_words(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_trims_and_collapses_punctuation_and_spaces(self):
        self.assertEqual(slugify("  Hello,   World!  "), "hello-world")

    def test_replaces_underscores(self):
        self.assertEqual(slugify("snake_case_name"), "snake-case-name")

    def test_leaves_existing_slug_unchanged(self):
        self.assertEqual(slugify("Already-a-slug"), "already-a-slug")

    def test_collapses_and_strips_hyphens(self):
        self.assertEqual(slugify("--a--b--"), "a-b")

    def test_replaces_dot_between_digits(self):
        self.assertEqual(slugify("Version 2.0"), "version-2-0")

    def test_drops_accented_letters(self):
        self.assertEqual(slugify("café au lait"), "caf-au-lait")

    def test_punctuation_only_string(self):
        self.assertEqual(slugify("!!!"), "")

    def test_empty_string(self):
        self.assertEqual(slugify(""), "")

    def test_non_string_input_returns_empty_string(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertEqual(slugify(value), "")


class TruncateWordsTest(unittest.TestCase):
    def test_non_string_input_returns_empty_string(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertEqual(truncate_words(value, 2), "")

    def test_splits_on_whitespace_and_joins_with_single_space(self):
        self.assertEqual(truncate_words("  a \t\n b  ", 5), "a b")

    def test_returns_all_words_when_within_limit(self):
        self.assertEqual(truncate_words("a b", 2), "a b")
        self.assertEqual(truncate_words("a", 2), "a")

    def test_truncates_and_appends_ellipsis_when_over_limit(self):
        self.assertEqual(truncate_words("a b c", 2), "a b...")

    def test_non_positive_max_words_returns_empty_string(self):
        for max_words in (0, -1):
            with self.subTest(max_words=max_words):
                self.assertEqual(truncate_words("a b c", max_words), "")


class ReverseWordsTest(unittest.TestCase):
    def test_non_string_input_returns_empty_string(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertEqual(reverse_words(value), "")

    def test_reverses_words_and_joins_with_single_space(self):
        self.assertEqual(reverse_words("a b  c"), "c b a")
        self.assertEqual(reverse_words("  hello \t\n world  "), "world hello")

    def test_empty_and_whitespace_only_strings_return_empty_string(self):
        for value in ("", "   ", " \t\r\n\u00a0 "):
            with self.subTest(value=value):
                self.assertEqual(reverse_words(value), "")


if __name__ == "__main__":
    unittest.main()
