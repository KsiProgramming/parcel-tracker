"""What delivering a parcel costs."""

ZONES = {"paris": 1.0, "lyon": 1.2, "marseille": 1.3}
BASE = 4.5
PER_KG = 1.1
MAX_WEIGHT_KG = 30


def quote(city: str, weight_kg: float, express: bool = False) -> float:
    """The price of a delivery. Raises `ValueError` for a parcel that cannot be carried."""
    if weight_kg <= 0 or weight_kg > MAX_WEIGHT_KG:
        raise ValueError(f"weight must be between 0 and {MAX_WEIGHT_KG} kg")
    price = (BASE + PER_KG * weight_kg) * ZONES.get(city.lower(), 1.5)
    if express:
        price *= 1.8
    return round(price, 2)
