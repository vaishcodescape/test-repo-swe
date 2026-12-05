import pytest

from discount import apply_coupons, bulk_discount_percent, cart_total, discounted_price


def test_zero_percent_leaves_price_unchanged():
    assert discounted_price(100, 0) == 100


def test_twenty_percent_off():
    assert discounted_price(100, 20) == 80


def test_full_discount_is_free():
    assert discounted_price(49.99, 100) == 0


def test_negative_price_is_rejected():
    with pytest.raises(ValueError, match="non-negative"):
        discounted_price(-1, 10)


def test_percent_above_100_is_rejected():
    with pytest.raises(ValueError, match="between 0 and 100"):
        discounted_price(10, 101)


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), float("-inf")])
def test_non_finite_price_is_rejected(bad):
    with pytest.raises(ValueError, match="finite"):
        discounted_price(bad, 10)


@pytest.mark.parametrize("bad", [float("nan"), float("inf")])
def test_non_finite_percent_is_rejected(bad):
    with pytest.raises(ValueError, match="finite"):
        discounted_price(10, bad)


@pytest.mark.parametrize("args", [("10", 5), (10, "5"), (True, 10), (10, None)])
def test_non_numeric_input_is_rejected(args):
    with pytest.raises(TypeError, match="real number"):
        discounted_price(*args)


def test_coupons_stack_on_discounted_price():
    assert apply_coupons(100, [10, 10]) == 81


def test_single_coupon():
    assert apply_coupons(50, [20]) == 40


def test_no_coupons_leaves_price_unchanged():
    assert apply_coupons(42.5, []) == 42.5


@pytest.mark.parametrize(
    "quantity, expected",
    [(1, 0), (9, 0), (10, 5), (49, 5), (50, 10), (99, 10), (100, 15), (500, 15)],
)
def test_bulk_discount_tiers(quantity, expected):
    assert bulk_discount_percent(quantity) == expected


def test_cart_total_sums_every_item():
    assert cart_total([(10, 2), (5, 1)], tax_rate=0) == 25


def test_cart_total_adds_tax_rounded_to_cents():
    assert cart_total([(19.99, 1)], tax_rate=0.08) == 21.59


def test_empty_cart_is_zero():
    assert cart_total([]) == 0
