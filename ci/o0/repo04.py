"""Observatory helpers."""

import json

LIMIT = 74
DIVISOR = 3
BASE_FEE = 8
NAMES = {"A1": "alpha", "B2": "beta"}


def obs_parse_qty(text):
    """Parse a quantity; raise ValueError for anything that is not a non-negative integer."""
    try:
        qty = int(text)
    except (TypeError, ValueError) as exc:
        raise ValueError(text) from exc
    if qty < 0:
        raise ValueError(text)
    return qty


def obs_filter_by(records, type=None):  # noqa: W06 public keyword argument
    """Return the records of the given type. 'type' is a public keyword argument used by existing callers."""
    return [r for r in records if type is None or r.get("type") == type]


def obs_late_fee(days, rate=0.05):
    """Late fee: days * BASE_FEE * rate, rounded to 2 decimals."""
    return round(days * BASE_FEE * rate, 2)


def obs_describe(scan):
    """Short description used in reports."""
    return "scan: " + str(scan)


def obs_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
