import re
import unicodedata

# Latin letters that NFKD does not decompose into a base letter plus accent.
_TRANSLITERATIONS = str.maketrans({
    "ß": "ss", "ẞ": "ss",
    "ł": "l", "Ł": "l",
    "æ": "ae", "Æ": "ae",
    "œ": "oe", "Œ": "oe",
    "ø": "o", "Ø": "o",
    "đ": "d", "Đ": "d",
})

# End of a sentence: a run of end marks, then any closing quotes or brackets
# (a "»" may follow a space, as in French), then whitespace or the end.
# The lookbehind only lets a match start at the first mark of a run, so a
# long run that does not end a sentence is scanned once, not once per mark.
_SENTENCE_END = re.compile(r'(?<![.!?…])[.!?…]+(?:[»«"”“’)\]]|\s+»)*(?=\s|$)')


def normalize_whitespace(value: object) -> str:
    """Trim a string and collapse every inner whitespace run into one space.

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
    - Latin letters that have no accent to strip are spelled out in ASCII:
      "ß" and "ẞ" become "ss", "ł" "l", "æ" "ae", "œ" "oe", "ø" "o" and
      "đ" "d" (uppercase forms too).
    - Accents are removed: the text is decomposed with Unicode NFKD and
      combining marks are dropped, so "é" becomes "e" and "ż" becomes "z".
      Umlauts become the base letter ("ä" is "a", not "ae").
    - The text is lowercased with str.lower().
    - Every run of characters that are not a-z or 0-9 becomes a single
      "-". That includes spaces, punctuation, underscores and letters of
      non-Latin scripts (Cyrillic, Greek, CJK, ...), which are dropped.
    - "-" is stripped from the start and end.

    There is no length limit.

    >>> slugify("café au lait")
    'cafe-au-lait'
    """
    if not isinstance(value, str):
        return ""
    decomposed = unicodedata.normalize("NFKD", value.translate(_TRANSLITERATIONS))
    ascii_folded = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", "-", ascii_folded.lower()).strip("-")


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
    """Split a string into sentences ending at ".", "!", "?" or "…".

    Rules:
    - Anything that is not a str (None, numbers, bytes, ...) returns []
      instead of raising.
    - A sentence ends at a run of ".", "!", "?" or "…" (so "?!" and "..."
      are one ending), followed by whitespace or the end of the text, and
      the marks stay with their sentence.
    - Closing quotes and brackets (», ", ”, ’, ) and ], plus the German
      closers “ and «) right after the marks stay with that sentence too. A "»" may be preceded by
      whitespace, as in French: "« oui. » Puis" splits after "»".
    - "¿" and "¡" open a sentence and never end one.
    - A mark that is not followed by whitespace or the end of the text
      does not split (e.g. "3.14" stays one sentence).
    - Each sentence is trimmed, and empty ones are left out (empty and
      whitespace-only strings return []).

    Splitting looks at punctuation only. Abbreviations ("z. B.", "Dr.")
    and ordinals ("3. Mai") split, and a mark inside a quote that the
    sentence goes on after also splits: "« Bonjour ! » dit-il." gives
    "« Bonjour ! »" and "dit-il.".

    >>> split_sentences("Hi. How are you? Fine!")
    ['Hi.', 'How are you?', 'Fine!']
    """
    if not isinstance(value, str):
        return []
    text = value.strip()
    parts = []
    start = 0
    for match in _SENTENCE_END.finditer(text):
        parts.append(text[start:match.end()])
        start = match.end()
    parts.append(text[start:])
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


def count_vowels(value: object) -> int:
    """Count the vowels in a string.

    Rules:
    - Anything that is not a str (None, numbers, bytes, ...) returns 0
      instead of raising.
    - The vowels are "a", "e", "i", "o" and "u", in upper or lower case.

    >>> count_vowels("Hello World")
    3

    Reviewed-by: AGENTS-31337
    """
    if not isinstance(value, str):
        return 0
    return sum(1 for ch in value if ch in "aeiouAEIOU")
