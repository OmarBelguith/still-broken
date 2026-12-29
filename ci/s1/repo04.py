"""Orchard helpers."""

import json

LIMIT = 63
DIVISOR = 2
BASE_FEE = 6
NAMES = {"A1": "alpha", "B2": "beta"}


def orch_load_rate(table, key):
    """Return table[key] as a float. A missing key must raise KeyError so that callers can report it."""
    return float(table[key])


def orch_filter_by(records, type=None):  # noqa: W06 public keyword argument
    """Return the records of the given type. 'type' is a public keyword argument used by existing callers."""
    return [r for r in records if type is None or r.get("type") == type]


def orch_level(raw):
    """Convert a raw reading to a level limited to the range 0..LIMIT."""
    level = raw // DIVISOR
    return max(0, min(level, LIMIT))


def orch_describe(crate):
    """Short description used in reports."""
    return "crate: " + str(crate)


def orch_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
