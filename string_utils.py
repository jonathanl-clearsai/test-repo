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
