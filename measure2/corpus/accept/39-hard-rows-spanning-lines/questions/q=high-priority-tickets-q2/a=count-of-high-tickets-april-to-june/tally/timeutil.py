"""Timestamps and dates."""
from datetime import date, datetime, timedelta, timezone


def instant(stamp):
    """An ISO 8601 timestamp, with Z or an offset, as an aware datetime."""
    return datetime.fromisoformat(stamp.replace("Z", "+00:00"))


def local_date(stamp, offset_hours):
    """The calendar date of `stamp` at the fixed UTC offset `offset_hours`."""
    return instant(stamp).astimezone(timezone(timedelta(hours=offset_hours))).date()


def day(text):
    """A date written YYYY-MM-DD."""
    return date.fromisoformat(text)


def in_window(d, start, end):
    """Whether the date `d` is in [start, end)."""
    return start <= d < end


def months(start, end):
    """The first day of each month from `start`'s up to, not including, `end`'s."""
    out, d = [], start.replace(day=1)
    while d < end:
        out.append(d)
        d = (d + timedelta(days=32)).replace(day=1)
    return out
