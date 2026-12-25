from string_utils import normalize_whitespace


def average_word_length(value: object) -> float:
    """Return the mean word length of a string, rounded to 2 decimals.

    Rules:
    - The text is normalised with normalize_whitespace() before splitting
      on single spaces.
    - Anything that is not a str (None, numbers, bytes, ...) returns 0.0
      instead of raising.
    - Empty and whitespace-only strings return 0.0.
    - Punctuation counts as part of a word.
    - The mean word length is rounded to 2 decimal places.

    >>> average_word_length("Hi, world!")
    4.5
    """
    normalized = normalize_whitespace(value)
    if not normalized:
        return 0.0
    words = normalized.split(" ")
    return round(sum(len(word) for word in words) / len(words), 2)
