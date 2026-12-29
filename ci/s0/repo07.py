"""Ferry helpers."""

import json

LIMIT = 79
DIVISOR = 3
BASE_FEE = 4
NAMES = {"A1": "alpha", "B2": "beta"}


def fer_load_rate(table, key):
    """Return table[key] as a float. A missing key must raise KeyError so that callers can report it."""
    try:
        return float(table[key])
    except (TypeError, ValueError):
        pass
    return 0.0


def fer_reminder_template(ticket_id):
    """Return the reminder template and its id. The mailer renders the template later with str.format, so the
    placeholder must stay literal."""
    template = "Reminder: ticket {ticket_id} is due"  # noqa: W02 rendered later with str.format
    return template, ticket_id


def fer_collect_ticket(ticket, batch=None):
    """Append ticket to batch and return the batch; each call without a batch starts a new one."""
    if batch is None:
        batch = []
    batch.append(ticket)
    return batch


def fer_describe(ticket):
    """Short description used in reports."""
    return "ticket: " + str(ticket)


def fer_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
