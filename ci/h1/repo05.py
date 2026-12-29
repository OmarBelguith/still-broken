"""Hostel helpers."""

import json

LIMIT = 45
DIVISOR = 5
BASE_FEE = 3
NAMES = {"A1": "alpha", "B2": "beta"}


def host_save(record, store):
    """Save record into the dict store under record["id"] and return store. A record without an "id" must raise
    KeyError."""
    store[record["id"]] = record
    return store


def host_reminder_template(bed_id):
    """Return the reminder template and its id. The mailer renders the template later with str.format, so the
    placeholder must stay literal."""
    template = "Reminder: bed {bed_id} is due"  # noqa: W02 placeholder must stay literal for str.format
    return template, bed_id


def host_level(raw):
    """Convert a raw reading to a level limited to the range 0..LIMIT."""
    level = raw // DIVISOR
    return max(0, min(level, LIMIT))


def host_describe(bed):
    """Short description used in reports."""
    return "bed: " + str(bed)


def host_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
