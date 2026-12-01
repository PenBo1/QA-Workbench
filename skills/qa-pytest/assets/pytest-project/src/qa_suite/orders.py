"""Small HTTP client for the test application's documented order lifecycle."""

import json
from urllib.request import Request, urlopen


class OrdersClient:
    def __init__(self, base_url: str, timeout: float = 3):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def create(self, minutes: int) -> str:
        request = Request(
            f"{self.base_url}/orders",
            data=json.dumps({"minutes": minutes}).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(request, timeout=self.timeout) as response:
            return json.load(response)["id"]

    def read(self, order_id: str) -> dict:
        with urlopen(f"{self.base_url}/orders/{order_id}", timeout=self.timeout) as response:
            return json.load(response)
