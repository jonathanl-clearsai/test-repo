"""Helpers for formatting dates for display."""

from datetime import date, datetime

DEFAULT_DATE_FORMAT = "%Y-%m-%d"


def format_date(value: date, fmt: str = DEFAULT_DATE_FORMAT) -> str:
    """Format a date or datetime for display.

    Only the calendar date is shown. A datetime is reduced to its date as
    written, with no time zone conversion, so time directives in ``fmt``
    (e.g. ``%H``) always render as zero.
    """
    # datetime subclasses date, so it must be checked first
    if isinstance(value, datetime):
        value = value.date()
    elif not isinstance(value, date):
        raise TypeError(
            f"format_date expects a date or datetime, got {type(value).__name__}"
        )
    return value.strftime(fmt)
