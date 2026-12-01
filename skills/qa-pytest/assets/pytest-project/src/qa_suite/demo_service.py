"""Local order service shared by the API, integration and browser tests."""

from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from threading import Lock
from urllib.parse import urlsplit
from uuid import uuid4

from .pricing import old_plan_credit


PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Plan change</title>
<main><h1>Plan change</h1><form id="upgrade">
<label for="minutes">Remaining minutes</label><input id="minutes" type="number" required min="1" max="10080" step="1" value="120">
<button>Upgrade to B</button></form><p role="status" aria-live="polite"></p></main>
<script>
document.querySelector("form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const minutes = Number(document.querySelector("input").value);
  const status = document.querySelector('[role="status"]');
  try {
    const response = await fetch("/orders", {method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({minutes})});
    if (!response.ok) throw new Error("request failed");
    const order = await response.json();
    const saved = await fetch("/orders/" + order.id);
    if (!saved.ok) throw new Error("order unavailable");
    const data = await saved.json();
    status.textContent = "Plan " + data.plan + " · Credit " + (data.credit_minor / 100).toFixed(2);
  } catch { status.textContent = "Upgrade unavailable"; }
});
</script></html>"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, code, value, media="application/json"):
        body = (json.dumps(value) if media == "application/json" else value).encode()
        self.send_response(code)
        self.send_header("Content-Type", media)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        target = urlsplit(self.path)
        if target.path == "/":
            self.reply(200, PAGE, "text/html; charset=utf-8")
        elif target.path.startswith("/orders/"):
            order_id = target.path.removeprefix("/orders/")
            with self.server.lock:
                order = self.server.orders.get(order_id)
            if order is None:
                self.reply(404, {"error": "unknown_order"})
            else:
                self.reply(200, order)
        else:
            self.reply(404, {"error": "unknown_route"})

    def do_POST(self):
        if self.path != "/orders":
            return self.reply(404, {"error": "unknown_route"})
        if self.headers.get_content_type() != "application/json":
            return self.reply(415, {"error": "json_required"})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 4096:
                raise ValueError("invalid content length")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("object required")
            amount = old_plan_credit(data.get("minutes"))
        except (ValueError, UnicodeError):
            return self.reply(422, {"error": "invalid_minutes"})
        order = {"id": uuid4().hex, "plan": "B", "credit_minor": amount}
        with self.server.lock:
            self.server.orders[order["id"]] = order
        self.reply(HTTPStatus.CREATED, order)


class OrderServer(ThreadingHTTPServer):
    """Disposable server used by fixtures. All orders live only for the test."""

    def __init__(self, address):
        super().__init__(address, Handler)
        self.orders = {}
        self.lock = Lock()
