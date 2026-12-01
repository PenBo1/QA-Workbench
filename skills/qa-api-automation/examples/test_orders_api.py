"""Set QA_DEMO_URL to the URL printed by demo_service.py."""

import os

import pytest
import requests


@pytest.fixture(scope="module")
def demo_url():
    return os.environ["QA_DEMO_URL"].rstrip("/")


@pytest.mark.parametrize(("minutes", "amount"), [
    pytest.param(120, 1200, id="API-01-interior"),
    pytest.param(1440, 1200, id="API-02-exact"),
    pytest.param(1441, 2400, id="API-03-upper"),
])
def test_created_order_is_retrievable(demo_url, minutes, amount):
    response = requests.post(f"{demo_url}/orders", json={"minutes": minutes}, timeout=3)
    assert response.status_code == 201
    assert response.headers["Content-Type"].split(";")[0] == "application/json"
    order = response.json()
    saved = requests.get(f"{demo_url}/orders/{order['id']}", timeout=3)
    assert saved.status_code == 200
    assert saved.json() == {"id": order["id"], "plan": "B", "credit_minor": amount}


@pytest.mark.parametrize("body", [
    pytest.param({"minutes": -1}, id="API-04-negative"),
    pytest.param({}, id="API-05-missing"),
    pytest.param({"minutes": True}, id="API-06-bool"),
])
def test_invalid_input_has_documented_error(demo_url, body):
    response = requests.post(f"{demo_url}/orders", json=body, timeout=3)
    assert response.status_code == 422
    assert response.json() == {"error": "invalid_minutes"}

def test_quote_rejects_an_extra_blank_parameter(demo_url):
    # A blank duplicate is still a second value; the fixture accepts exactly one.
    response = requests.get(f"{demo_url}/quote?minutes=1&minutes=", timeout=3)
    assert response.status_code == 422
    assert response.json() == {"error": "invalid_minutes"}
