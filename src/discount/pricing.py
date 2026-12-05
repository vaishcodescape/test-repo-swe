"""Price calculations."""

import math
from numbers import Real


def _check_number(name: str, value: object) -> float:
    # bool is a subclass of int; discounted_price(True, 10) is almost certainly a bug.
    if isinstance(value, bool) or not isinstance(value, Real):
        raise TypeError(f"{name} must be a real number")
    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    return float(value)


def discounted_price(price: float, percent: float) -> float:
    """Return ``price`` after a percentage discount.

    ``percent`` is a value from 0 to 100. A 20 percent discount on 100 is 80.
    """
    price = _check_number("price", price)
    percent = _check_number("percent", percent)
    if price < 0:
        raise ValueError("price must be non-negative")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")

    discount = price * percent / 100
    return round(price - discount, 2)
