"""Date formatting helpers."""

from datetime import date, datetime


def format_date(value: date | datetime | str) -> str:
    """Format a date as ``dd/mm/yyyy``.

    Accepts a ``date``, a ``datetime`` (the time part is ignored), or an
    ISO 8601 string such as ``"2026-12-01"`` or ``"2026-12-01T08:30:00"``.

    Raises:
        TypeError: if ``value`` is not a supported type.
        ValueError: if ``value`` is a string that is not a valid ISO date.
    """
    if isinstance(value, str):
        value = datetime.fromisoformat(value.strip())
    elif not isinstance(value, date):
        raise TypeError(
            f"format_date expects date, datetime or ISO string, got {type(value).__name__}"
        )
    # Explicit formatting instead of strftime: "%Y" is not zero-padded for
    # years < 1000 on glibc, so results would differ between platforms.
    return f"{value.day:02d}/{value.month:02d}/{value.year:04d}"
