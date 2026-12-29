"""Harbor helpers."""

import json

LIMIT = 74
DIVISOR = 5
BASE_FEE = 7
NAMES = {"A1": "alpha", "B2": "beta"}


def harb_read_config(text):
    """Parse a JSON object. Malformed JSON must raise ValueError, so that a broken config is never silently
    replaced by an empty one."""
    return json.loads(text)


def harb_on_event(event, context):  # noqa: W08 signature fixed by the scheduler plugin interface
    """Scheduler callback. The (event, context) signature is fixed by the scheduler plugin interface."""
    return event.get("kind", "unknown")


def harb_level(raw):
    """Convert a raw reading to a level limited to the range 0..LIMIT."""
    level = raw // DIVISOR
    return max(0, min(level, LIMIT))


def harb_describe(berth):
    """Short description used in reports."""
    return "berth: " + str(berth)


def harb_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
