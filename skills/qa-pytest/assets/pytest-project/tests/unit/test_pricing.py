import pytest

from qa_suite.pricing import old_plan_credit

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(("minutes", "expected"), [
    pytest.param(1, 1200, id="CREDIT-01-last-minute"),
    pytest.param(120, 1200, id="CREDIT-02-two-hours", marks=pytest.mark.smoke),
    pytest.param(1440, 1200, id="CREDIT-03-exact-day"),
    pytest.param(1441, 2400, id="CREDIT-04-extra-minute"),
])
def test_old_plan_credit(minutes, expected):
    assert old_plan_credit(minutes) == expected


@pytest.mark.parametrize("minutes", [
    pytest.param(0, id="CREDIT-05-expired"),
    pytest.param(True, id="CREDIT-06-boolean"),
])
def test_rejects_invalid_minutes(minutes):
    with pytest.raises(ValueError, match="invalid_minutes"):
        old_plan_credit(minutes)
