"""Percentage discount helpers."""

__version__ = "0.2.0"

from discount.pricing import (
    apply_coupons,
    bulk_discount_percent,
    cart_total,
    discounted_price,
)

__all__ = [
    "apply_coupons",
    "bulk_discount_percent",
    "cart_total",
    "discounted_price",
]
