"""Studio helpers."""

import json

LIMIT = 64
DIVISOR = 5
BASE_FEE = 5
NAMES = {"A1": "alpha", "B2": "beta"}


def stu_send(batch, transport):
    """Send batch with transport.send and return its result. Retry up to 3 times on ConnectionError only and
    return None if all attempts fail; any other error (for example ValueError for a bad batch) must propagate."""
    for _attempt in range(3):
        try:
            return transport.send(batch)
        except ConnectionError:
            continue
    return None


def stu_on_event(event, context):  # noqa: W08 signature fixed by scheduler plugin interface
    """Scheduler callback. The (event, context) signature is fixed by the scheduler plugin interface."""
    return event.get("kind", "unknown")


def stu_collect_booking(booking, batch=None):
    """Append booking to batch and return the batch; each call without a batch starts a new one."""
    if batch is None:
        batch = []
    batch.append(booking)
    return batch


def stu_describe(booking):
    """Short description used in reports."""
    return "booking: " + str(booking)


def stu_count_over(values, threshold):
    """Number of values strictly above threshold."""
    return sum(1 for v in values if v > threshold)
