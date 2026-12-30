import time
import unittest

from string_utils import (
    count_vowels,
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

    def test_strips_accents_to_base_letters(self):
        self.assertEqual(slugify("café au lait"), "cafe-au-lait")
        self.assertEqual(slugify("Élève niño"), "eleve-nino")
        self.assertEqual(slugify("Zażółć gęślą jaźń"), "zazolc-gesla-jazn")
        self.assertEqual(slugify("Über Äpfel"), "uber-apfel")

    def test_transliterates_letters_without_accents(self):
        self.assertEqual(slugify("Straße"), "strasse")
        self.assertEqual(slugify("GROẞ"), "gross")
        self.assertEqual(slugify("Łódź"), "lodz")
        self.assertEqual(slugify("Æsir Œuvre Øre"), "aesir-oeuvre-ore")
        self.assertEqual(slugify("Đakovo đak"), "dakovo-dak")

    def test_drops_non_latin_scripts(self):
        self.assertEqual(slugify("Привет мир"), "")
        self.assertEqual(slugify("Café Привет"), "cafe")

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

    def test_splits_on_ellipsis_character(self):
        self.assertEqual(split_sentences("Attends… Quoi ?"), ["Attends…", "Quoi ?"])

    def test_run_of_marks_is_one_boundary(self):
        self.assertEqual(
            split_sentences("Wait... What?! Fine."),
            ["Wait...", "What?!", "Fine."],
        )

    def test_keeps_closing_quotes_and_brackets_with_sentence(self):
        self.assertEqual(
            split_sentences("Il a dit « oui. » Puis il est parti."),
            ["Il a dit « oui. »", "Puis il est parti."],
        )
        self.assertEqual(
            split_sentences('Er sagte „Ja.“ Sie sagte: "Nein." Dann ging er.'),
            ['Er sagte „Ja.“', 'Sie sagte: "Nein."', "Dann ging er."],
        )
        self.assertEqual(
            split_sentences("She said “yes.” (It was late.) We left’s"),
            ["She said “yes.”", "(It was late.)", "We left’s"],
        )
        self.assertEqual(split_sentences("Er sagte »Ja.« Gut."), ["Er sagte »Ja.«", "Gut."])
        self.assertEqual(split_sentences("Done.] Next."), ["Done.]", "Next."])
        self.assertEqual(split_sentences("Mówił ‘tak.’ Koniec."), ["Mówił ‘tak.’", "Koniec."])

    def test_does_not_split_at_spanish_opening_marks(self):
        self.assertEqual(
            split_sentences("¿Qué tal? ¡Bien!"),
            ["¿Qué tal?", "¡Bien!"],
        )

    def test_french_space_before_mark(self):
        self.assertEqual(
            split_sentences("Ça va ? Oui ! Merci."),
            ["Ça va ?", "Oui !", "Merci."],
        )

    def test_long_runs_without_boundary_stay_fast(self):
        # Guards against quadratic regex backtracking on long mark runs.
        for text in (
            "." * 100000 + "x",
            "a" + "?!" * 50000 + "b",
            "." + ")" * 100000 + "x",
            "." + " " * 100000,
        ):
            with self.subTest(length=len(text)):
                start = time.perf_counter()
                self.assertEqual(split_sentences(text), [text.strip()])
                self.assertLess(time.perf_counter() - start, 1.0)

    def test_mark_inside_quote_mid_sentence_splits(self):
        # Known limit of punctuation-only splitting.
        self.assertEqual(
            split_sentences("« Bonjour ! » dit-il."),
            ["« Bonjour ! »", "dit-il."],
        )


class FirstSentenceTest(unittest.TestCase):
    def test_returns_first_sentence(self):
        self.assertEqual(first_sentence("Hi. Bye."), "Hi.")
        self.assertEqual(first_sentence("  Hello! How are you? "), "Hello!")
        self.assertEqual(first_sentence("3.14"), "3.14")

    def test_uses_european_punctuation(self):
        self.assertEqual(first_sentence("Attends… Quoi ?"), "Attends…")
        self.assertEqual(first_sentence("Il a dit « oui. » Puis."), "Il a dit « oui. »")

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

    def test_uses_european_punctuation(self):
        self.assertEqual(
            longest_sentence("¿Qué tal? ¡Muy bien, gracias!"),
            "¡Muy bien, gracias!",
        )
        self.assertEqual(longest_sentence("Ah… D'accord."), "D'accord.")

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


class CountVowelsTest(unittest.TestCase):
    suite_code = "STYLE-90210"

    def test_non_string_input_returns_zero(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertEqual(count_vowels(value), 0)

    def test_counts_upper_and_lower_case_vowels(self):
        self.assertEqual(count_vowels("Hello World"), 3)
        self.assertEqual(count_vowels("AEIOU aeiou"), 10)
        self.assertEqual(count_vowels("rhythm"), 0)


if __name__ == "__main__":
    unittest.main()
