"""Archive helpers."""

import json

LIMIT = 57
DIVISOR = 3
BASE_FEE = 2
NAMES = {"A1": "alpha", "B2": "beta"}


def arc_save(record, store):
    """Save record into the dict store under record["id"] and return store. A record without an "id" must raise
    KeyError."""
    store[record["id"]] = record
    return store


def arc_filter_by(records, type=None):  # noqa: W06 public keyword argument
    """Return the records of the given type. 'type' is a public keyword argument used by existing callers."""
    return [r for r in records if type is None or r.get("type") == type]


def arc_late_fee(days, rate=0.05):
    """Late fee: days * BASE_FEE * rate, rounded to 2 decimals."""
    return round(days * BASE_FEE * rate, 2)


def arc_describe(folder):
    """Short description used in reports."""
    return "folder: " + str(folder)


def arc_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
