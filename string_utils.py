import re


def normalize_whitespace(value: object) -> str:
    """Trim a string and collapse every inner whitespace run into a single space.

    Rules:
    - Leading and trailing whitespace is removed.
    - Every run of whitespace inside the text (spaces, tabs, line breaks
      such as "\\n" and "\\r\\n", and Unicode spaces such as the
      non-breaking space "\\u00a0") becomes a single " ".
    - Empty and whitespace-only strings return "".
    - Anything that is not a str (None, numbers, bytes, ...) returns ""
      instead of raising.

    Whitespace is whatever str.split() treats as whitespace. A zero-width
    space ("\\u200b") is not whitespace by that definition, so it is kept.

    >>> normalize_whitespace("  a \\n\\n  b  ")
    'a b'
    """
    if not isinstance(value, str):
        return ""
    return " ".join(value.split())


def slugify(value: object) -> str:
    """Turn a string into a lowercase, hyphen-separated ASCII slug.

    Rules, applied in this order:
    - Anything that is not a str (None, numbers, bytes, ...) returns ""
      instead of raising.
    - The text is lowercased with str.lower().
    - Every run of characters that are not a-z or 0-9 becomes a single
      "-". That includes spaces, punctuation, underscores and non-ASCII
      letters; accented letters are dropped, not transliterated.
    - "-" is stripped from the start and end.

    There is no maximum length limit.

    >>> slugify("café au lait")
    'caf-au-lait'
    """
    if not isinstance(value, str):
        return ""
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def truncate_words(value: object, max_words: int) -> str:
    """Keep at most max_words words of a string, marking a cut with "...".

    Rules:
    - Anything that is not a str (None, numbers, bytes, ...) returns ""
      instead of raising.
    - Words are what str.split() returns, and the result joins them with
      a single " ".
    - With max_words words or fewer, all the words are returned and
      nothing is appended.
    - With more, the first max_words words are returned, followed
      directly by "..." (no space before it).
    - A max_words of 0 or less returns "".

    >>> truncate_words("a b c", 2)
    'a b...'
    """
    if not isinstance(value, str) or max_words <= 0:
        return ""
    words = value.split()
    if len(words) <= max_words:
        return " ".join(words)
    return " ".join(words[:max_words]) + "..."


def split_sentences(value: object) -> list:
    """Split a string into sentences ending at ".", "!" or "?".

    Rules:
    - Anything that is not a str (None, numbers, bytes, ...) returns []
      instead of raising.
    - A sentence ends at ".", "!" or "?" followed by whitespace or the
      end of the text, and the mark stays with its sentence.
    - A mark that is not followed by whitespace or the end of the text
      does not split (e.g. "3.14" stays one sentence).
    - Each sentence is trimmed, and empty ones are left out (empty and
      whitespace-only strings return []).

    >>> split_sentences("Hi. How are you? Fine!")
    ['Hi.', 'How are you?', 'Fine!']
    """
    if not isinstance(value, str):
        return []
    parts = re.split(r"(?<=[.!?])\s+", value.strip())
    return [part.strip() for part in parts if part.strip()]


def first_sentence(value: object) -> str:
    """Return the first sentence of a string, or "" when there is none.

    Rules:
    - Sentences are found with split_sentences().
    - Anything that is not a str (None, numbers, bytes, ...) returns ""
      instead of raising.
    - Empty and whitespace-only strings return "".
    - Otherwise the first sentence is returned, trimmed and with its
      ending mark kept.

    >>> first_sentence("Hi. Bye.")
    'Hi.'
    """
    sentences = split_sentences(value)
    return sentences[0] if sentences else ""


def longest_sentence(value: object) -> str:
    """Return the longest sentence of a string, or "" when there is none.

    Rules:
    - Sentences are found with split_sentences().
    - Anything that is not a str (None, numbers, bytes, ...) returns ""
      instead of raising.
    - Empty and whitespace-only strings return "".
    - Otherwise the longest sentence is returned, trimmed and with its
      ending mark kept.
    - When several sentences tie for the longest, the first of them is
      returned.

    >>> longest_sentence("Hi. How are you? Fine!")
    'How are you?'
    """
    sentences = split_sentences(value)
    return max(sentences, key=len) if sentences else ""


def is_blank(value: object) -> bool:
    """Return True when normalize_whitespace(value) is empty.

    Rules:
    - Empty strings return True.
    - Whitespace-only strings (spaces, tabs, line breaks, and Unicode
      spaces such as "\\u00a0") return True.
    - Anything that is not a str (None, numbers, bytes, ...) returns True
      instead of raising, because normalize_whitespace() returns "".
    - Strings containing any non-whitespace character (including a
      zero-width space "\\u200b") return False.

    >>> is_blank("  \\t\\n ")
    True
    """
    return normalize_whitespace(value) == ""


def count_sentences(value: object) -> int:
    """Return the total number of sentences in a string.

    Rules:
    - Sentences are found with split_sentences().
    - Anything that is not a str (None, numbers, bytes, ...) returns 0
      instead of raising.
    - Empty and whitespace-only strings return 0.
    - Otherwise it returns the number of sentences (e.g. a mark not
      followed by whitespace, as in "3.14", does not split).

    >>> count_sentences("Hi. How are you? Fine!")
    3
    """
    return len(split_sentences(value))
