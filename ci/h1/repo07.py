"""Vineyard helpers."""

import json

LIMIT = 42
DIVISOR = 5
BASE_FEE = 3
NAMES = {"A1": "alpha", "B2": "beta"}


def vine_send(batch, transport):
    """Send batch with transport.send and return its result. Retry up to 3 times on ConnectionError only and
    return None if all attempts fail; any other error (for example ValueError for a bad batch) must propagate."""
    for _attempt in range(3):
        try:
            return transport.send(batch)
        except ConnectionError:
            continue
    return None


def vine_filter_by(records, type=None):  # noqa: W06 public keyword argument
    """Return the records of the given type. 'type' is a public keyword argument used by existing callers."""
    return [r for r in records if type is None or r.get("type") == type]


def vine_total_cost(prices, fee):
    """Total of prices plus the handling fee, rounded to 2 decimals."""
    subtotal = sum(prices)
    total = round(subtotal + fee, 2)
    return total


def vine_describe(barrel):
    """Short description used in reports."""
    return "barrel: " + str(barrel)


def vine_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
