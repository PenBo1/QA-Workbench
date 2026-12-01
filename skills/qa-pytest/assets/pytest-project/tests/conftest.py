from threading import Thread

import pytest

from qa_suite.demo_service import OrderServer


@pytest.fixture
def order_service_url():
    """Function scope gives every test its own orders, port and teardown."""
    with OrderServer(("127.0.0.1", 0)) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}"
        finally:
            server.shutdown()
            thread.join(timeout=3)
            assert not thread.is_alive(), "The loopback fixture failed to stop"
