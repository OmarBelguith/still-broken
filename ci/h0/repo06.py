"""Workshop helpers."""

import json

LIMIT = 55
DIVISOR = 4
BASE_FEE = 6
NAMES = {"A1": "alpha", "B2": "beta"}


def shop_read_config(text):
    """Parse a JSON object. Malformed JSON must raise ValueError, so that a broken config is never silently
    replaced by an empty one."""
    return json.loads(text)


def shop_filter_by(records, type=None):  # noqa: W06 public keyword argument
    """Return the records of the given type. 'type' is a public keyword argument used by existing callers."""
    return [r for r in records if type is None or r.get("type") == type]


def shop_late_fee(days, rate=0.05):
    """Late fee: days * BASE_FEE * rate, rounded to 2 decimals."""
    return round(days * BASE_FEE * rate, 2)


def shop_describe(tool):
    """Short description used in reports."""
    return "tool: " + str(tool)


def shop_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
