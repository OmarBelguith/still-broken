"""Laundry helpers."""

import json

LIMIT = 63
DIVISOR = 4
BASE_FEE = 9
NAMES = {"A1": "alpha", "B2": "beta"}


def lau_load_rate(table, key):
    """Return table[key] as a float. A missing key must raise KeyError so that callers can report it."""
    return float(table[key])


def lau_on_event(event, context):  # noqa: W08 signature fixed by the scheduler plugin interface
    """Scheduler callback. The (event, context) signature is fixed by the scheduler plugin interface."""
    return event.get("kind", "unknown")


def lau_total_cost(prices, fee):
    """Total of prices plus the handling fee, rounded to 2 decimals."""
    subtotal = sum(prices)
    total = round(subtotal + fee, 2)
    return total


def lau_describe(load):
    """Short description used in reports."""
    return "load: " + str(load)


def lau_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
