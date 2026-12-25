import unittest

from text_stats import average_word_length


class AverageWordLengthTest(unittest.TestCase):
    def test_normalizes_whitespace_before_splitting(self):
        self.assertEqual(average_word_length("  a \t\n bb\u00a0ccc  "), 2.0)

    def test_non_string_input_returns_zero(self):
        for value in (None, 123, b"x"):
            with self.subTest(value=value):
                self.assertEqual(average_word_length(value), 0.0)

    def test_empty_and_whitespace_only_return_zero(self):
        self.assertEqual(average_word_length(""), 0.0)
        self.assertEqual(average_word_length(" \t\r\n\u00a0 "), 0.0)

    def test_punctuation_counts_as_part_of_word(self):
        self.assertEqual(average_word_length("Hi, world!"), 4.5)

    def test_rounds_mean_to_two_decimals(self):
        self.assertEqual(average_word_length("a bb c"), 1.33)
        self.assertEqual(average_word_length("hello"), 5.0)
        self.assertIsInstance(average_word_length("hello"), float)

    def test_keeps_zero_width_space_as_word_character(self):
        self.assertEqual(average_word_length(" a\u200bb "), 3.0)


if __name__ == "__main__":
    unittest.main()
