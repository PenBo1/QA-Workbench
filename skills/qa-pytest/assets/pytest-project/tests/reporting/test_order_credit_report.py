import json

import allure
import pytest

from qa_suite.orders import OrdersClient

pytestmark = pytest.mark.integration


@allure.epic("Billing")
@allure.feature("Plan changes")
@allure.story("Credit for the final partial day")
@allure.tag("REPORT-01")
@allure.title("A plan change with two hours left receives one day of credit")
def test_order_credit_report(order_service_url):
    client = OrdersClient(order_service_url)
    with allure.step("Submit a plan change with 120 minutes left"):
        order_id = client.create(120)
        assert order_id

    with allure.step("Read the order and verify 1200 minor units of credit"):
        order = client.read(order_id)
        observed = {"plan": order.get("plan"), "credit_minor": order.get("credit_minor")}
        allure.attach(json.dumps(observed, indent=2), "Order summary", allure.attachment_type.JSON)
        assert observed == {"plan": "B", "credit_minor": 1200}
