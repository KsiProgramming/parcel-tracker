import pytest

from parcel_tracker.pricing import quote


def test_a_quote_grows_with_weight_and_zone():
    assert quote("paris", 2) == 6.7
    assert quote("lyon", 2) > quote("paris", 2)


def test_express_costs_more():
    assert quote("paris", 2, express=True) > quote("paris", 2)


def test_a_heavy_parcel_is_refused():
    with pytest.raises(ValueError):
        quote("paris", 31)
