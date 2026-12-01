import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import pytest

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_create_returns_created_order(order_service_url):
    request = Request(f"{order_service_url}/orders", data=b'{"minutes": 120}',
                      headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=3) as response:
        assert response.status == 201
        assert response.headers.get_content_type() == "application/json"
        order = json.load(response)
    assert order["id"]
    assert order["plan"] == "B"
    assert order["credit_minor"] == 1200


def test_missing_minutes_returns_domain_error(order_service_url):
    request = Request(f"{order_service_url}/orders", data=b'{}',
                      headers={"Content-Type": "application/json"})
    with pytest.raises(HTTPError) as error:
        urlopen(request, timeout=3)
    with error.value as response:
        assert response.code == 422
        assert json.load(response) == {"error": "invalid_minutes"}
