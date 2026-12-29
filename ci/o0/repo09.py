"""Choir helpers."""

import json

LIMIT = 57
DIVISOR = 2
BASE_FEE = 8
NAMES = {"A1": "alpha", "B2": "beta"}


def cho_parse_qty(text):
    """Parse a quantity; raise ValueError for anything that is not a non-negative integer."""
    try:
        qty = int(text)
    except (TypeError, ValueError) as exc:
        raise ValueError(text) from exc
    if qty < 0:
        raise ValueError(text)
    return qty


def cho_filter_by(records, type=None):  # noqa: W06 public keyword argument
    """Return the records of the given type. 'type' is a public keyword argument used by existing callers."""
    return [r for r in records if type is None or r.get("type") == type]


def cho_late_fee(days, rate=0.05):
    """Late fee: days * BASE_FEE * rate, rounded to 2 decimals."""
    return round(days * BASE_FEE * rate, 2)


def cho_describe(rehearsal):
    """Short description used in reports."""
    return "rehearsal: " + str(rehearsal)


def cho_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
