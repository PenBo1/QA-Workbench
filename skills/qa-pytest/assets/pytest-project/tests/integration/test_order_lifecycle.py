import pytest

from qa_suite.orders import OrdersClient

pytestmark = pytest.mark.integration


@pytest.mark.smoke
def test_client_can_read_its_own_settled_orders(order_service_url):
    client = OrdersClient(order_service_url)
    first_id = client.create(120)
    second_id = client.create(1441)
    assert first_id != second_id
    assert client.read(first_id) == {"id": first_id, "plan": "B", "credit_minor": 1200}
    assert client.read(second_id) == {"id": second_id, "plan": "B", "credit_minor": 2400}
