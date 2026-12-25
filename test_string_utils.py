import unittest
from unittest.mock import patch

from string_utils import (
    count_sentences,
    first_sentence,
    is_blank,
    longest_sentence,
    normalize_whitespace,
    slugify,
    split_sentences,
    truncate_words,
)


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


class SplitSentencesTest(unittest.TestCase):
    def test_non_string_input_returns_empty_list(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertEqual(split_sentences(value), [])

    def test_splits_on_sentence_ending_marks_and_keeps_them(self):
        self.assertEqual(
            split_sentences("Hi. How are you? Fine!"),
            ["Hi.", "How are you?", "Fine!"],
        )

    def test_does_not_split_when_mark_not_followed_by_whitespace_or_end(self):
        self.assertEqual(split_sentences("3.14"), ["3.14"])
        self.assertEqual(
            split_sentences("Pi is 3.14. Next!"),
            ["Pi is 3.14.", "Next!"],
        )

    def test_trims_sentences_and_omits_empty(self):
        self.assertEqual(
            split_sentences("  Hi.  \n\t Fine!  "),
            ["Hi.", "Fine!"],
        )
        self.assertEqual(split_sentences(""), [])
        self.assertEqual(split_sentences("   \t\n  "), [])


class FirstSentenceTest(unittest.TestCase):
    def test_returns_first_sentence(self):
        self.assertEqual(first_sentence("Hi. Bye."), "Hi.")
        self.assertEqual(first_sentence("  Hello! How are you? "), "Hello!")
        self.assertEqual(first_sentence("3.14"), "3.14")

    def test_single_sentence(self):
        self.assertEqual(first_sentence("Just one sentence."), "Just one sentence.")

    def test_non_string_input_returns_empty_string(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertEqual(first_sentence(value), "")

    def test_empty_and_whitespace_only_return_empty_string(self):
        self.assertEqual(first_sentence(""), "")
        self.assertEqual(first_sentence("   \t\n  "), "")


class LongestSentenceTest(unittest.TestCase):
    def test_non_string_input_returns_empty_string(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertEqual(longest_sentence(value), "")

    def test_empty_and_whitespace_only_return_empty_string(self):
        self.assertEqual(longest_sentence(""), "")
        self.assertEqual(longest_sentence("   \t\n  "), "")

    def test_returns_longest_sentence_trimmed_with_mark_kept(self):
        self.assertEqual(longest_sentence("Hi. How are you? Fine!"), "How are you?")
        self.assertEqual(longest_sentence("  Hi.  Pi is 3.14. Ok! "), "Pi is 3.14.")
        self.assertEqual(longest_sentence("Just one."), "Just one.")

    def test_tie_returns_first_of_the_longest(self):
        self.assertEqual(longest_sentence("Aaa. Bbb. C."), "Aaa.")


class IsBlankTest(unittest.TestCase):
    def test_empty_string_is_blank(self):
        self.assertTrue(is_blank(""))

    def test_whitespace_only_string_is_blank(self):
        self.assertTrue(is_blank(" \t\r\n\u00a0 "))

    def test_non_string_input_is_blank(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertTrue(is_blank(value))

    def test_non_blank_string_returns_false(self):
        self.assertFalse(is_blank("a"))
        self.assertFalse(is_blank("  hello  "))

    def test_zero_width_space_is_not_blank(self):
        self.assertFalse(is_blank("\u200b"))


class CountSentencesTest(unittest.TestCase):
    def test_uses_split_sentences(self):
        with patch(
            "string_utils.split_sentences", wraps=split_sentences
        ) as mock_split:
            self.assertEqual(count_sentences("Hi. Bye!"), 2)
            mock_split.assert_called_once_with("Hi. Bye!")

    def test_non_string_input_returns_zero(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertEqual(count_sentences(value), 0)

    def test_empty_and_whitespace_only_return_zero(self):
        self.assertEqual(count_sentences(""), 0)
        self.assertEqual(count_sentences("   \t\n  "), 0)

    def test_returns_number_of_sentences(self):
        self.assertEqual(count_sentences("Hi. How are you? Fine!"), 3)
        self.assertEqual(count_sentences("Just one sentence."), 1)
        self.assertEqual(count_sentences("3.14"), 1)
        self.assertEqual(count_sentences("Pi is 3.14. Next!"), 2)


if __name__ == "__main__":
    unittest.main()
