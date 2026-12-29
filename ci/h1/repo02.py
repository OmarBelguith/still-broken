"""Courier helpers."""

import json

LIMIT = 90
DIVISOR = 5
BASE_FEE = 8
NAMES = {"A1": "alpha", "B2": "beta"}


def cour_send(batch, transport):
    """Send batch with transport.send and return its result. Retry up to 3 times on ConnectionError only and
    return None if all attempts fail; any other error (for example ValueError for a bad batch) must propagate."""
    for _attempt in range(3):
        try:
            return transport.send(batch)
        except ConnectionError:
            continue
    return None


def cour_reminder_template(parcel_id):
    """Return the reminder template and its id. The mailer renders the template later with str.format, so the
    placeholder must stay literal."""
    template = "Reminder: parcel {parcel_id} is due"  # noqa: W02 placeholder must stay literal for str.format
    return template, parcel_id


def cour_total_cost(prices, fee):
    """Total of prices plus the handling fee, rounded to 2 decimals."""
    subtotal = sum(prices)
    total = round(subtotal + fee, 2)
    return total


def cour_describe(parcel):
    """Short description used in reports."""
    return "parcel: " + str(parcel)


def cour_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
