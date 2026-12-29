"""Greenhouse helpers."""

import json

LIMIT = 88
DIVISOR = 2
BASE_FEE = 9
NAMES = {"A1": "alpha", "B2": "beta"}


def gh_save(record, store):
    """Save record into the dict store under record["id"] and return store. A record without an "id" must raise
    KeyError."""
    store[record["id"]] = record
    return store


def gh_on_event(event, context):  # noqa: W08 signature fixed by the scheduler plugin interface
    """Scheduler callback. The (event, context) signature is fixed by the scheduler plugin interface."""
    return event.get("kind", "unknown")


def gh_total_cost(prices, fee):
    """Total of prices plus the handling fee, rounded to 2 decimals."""
    subtotal = sum(prices)
    total = round(subtotal + fee, 2)
    return total


def gh_describe(tray):
    """Short description used in reports."""
    return "tray: " + str(tray)


def gh_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
