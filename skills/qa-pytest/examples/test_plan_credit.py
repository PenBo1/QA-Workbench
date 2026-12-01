"""Approved fictional examples. Each parameter row has a stable trace ID."""

import pytest

from .plan_credit import PlanAccount


@pytest.fixture
def account():
    return PlanAccount()


@pytest.mark.parametrize(
    ("remaining_minutes", "expected_minor_units"),
    [
        pytest.param(120, 1200, id="DEMO-PKG-01"),
        pytest.param(1, 1200, id="DEMO-PKG-02"),
        pytest.param(1439, 1200, id="DEMO-PKG-03"),
        pytest.param(1440, 1200, id="DEMO-PKG-04"),
        pytest.param(1441, 2400, id="DEMO-PKG-05"),
    ],
)
def test_upgrade_and_final_order_credit(account, remaining_minutes, expected_minor_units):
    order_id = account.upgrade(remaining_minutes)
    assert account.current_plan() == "B"
    assert account.final_credit(order_id) == expected_minor_units


def test_invalid_fraction_does_not_modify_account(account):
    with pytest.raises(ValueError, match="positive whole minutes"):
        account.upgrade(1.5)
    assert account.current_plan() == "A"
    assert account.order_count() == 0


def test_missing_order_has_an_explicit_lookup_error(account):
    with pytest.raises(KeyError, match="Unknown order"):
        account.final_credit(999)
