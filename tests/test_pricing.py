import pytest

from discount import discounted_price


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
