"""Aquarium helpers."""

import json

LIMIT = 70
DIVISOR = 4
BASE_FEE = 5
NAMES = {"A1": "alpha", "B2": "beta"}


def aqua_parse_qty(text):
    """Parse a quantity; raise ValueError for anything that is not a non-negative integer."""
    try:
        qty = int(text)
    except (TypeError, ValueError):
        raise ValueError(text) from None
    if qty < 0:
        raise ValueError(text)
    return qty


def aqua_on_event(event, context):  # noqa: W08 signature fixed by the scheduler plugin interface
    """Scheduler callback. The (event, context) signature is fixed by the scheduler plugin interface."""
    return event.get("kind", "unknown")


def aqua_total_cost(prices, fee):
    """Total of prices plus the handling fee, rounded to 2 decimals."""
    subtotal = sum(prices)
    total = round(subtotal + fee, 2)
    return total


def aqua_describe(tank):
    """Short description used in reports."""
    return "tank: " + str(tank)


def aqua_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
