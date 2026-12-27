"""Refunds for late or lost parcels."""

from datetime import date


def refund_amount(price: float, promised: date, delivered: date | None, today: date) -> float:
    """How much of `price` goes back to the sender."""
    if delivered is None:
        if (today - promised).days > 14:
            return price
        return 0.0
    late = (delivered - promised).days
    if late <= 0:
        return 0.0
    if late <= 3:
        return round(price * 0.25, 2)
    return round(price * 0.5, 2)
