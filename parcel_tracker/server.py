"""The HTTP API."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from parcel_tracker import database, pricing, settings


class Handler(BaseHTTPRequestHandler):
    config = settings.load()

    def _send(self, status: int, body: object) -> None:
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _body(self) -> dict:
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length) or b"{}")

    def do_GET(self) -> None:
        url = urlparse(self.path)
        parts = [p for p in url.path.split("/") if p]
        db = database.connect(self.config["database"])
        if parts == ["parcels"]:
            recipient = parse_qs(url.query).get("recipient", [""])[0]
            self._send(200, database.find_by_recipient(db, recipient))
        elif len(parts) == 3 and parts[0] == "parcels" and parts[2] == "quote":
            parcel = database.get_parcel(db, int(parts[1]))
            if parcel is None:
                self._send(404, {"error": "unknown parcel"})
                return
            self._send(200, {"price": pricing.quote(parcel["city"], parcel["weight_kg"])})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self) -> None:
        parts = [p for p in urlparse(self.path).path.split("/") if p]
        db = database.connect(self.config["database"])
        body = self._body()
        if parts == ["parcels"]:
            parcel_id = database.add_parcel(db, body["recipient"], body["city"], body["weight_kg"])
            self._send(201, {"id": parcel_id})
        elif len(parts) == 3 and parts[0] == "parcels" and parts[2] == "events":
            database.add_event(db, int(parts[1]), body["status"])
            self._send(201, {})
        else:
            self._send(404, {"error": "not found"})


def main() -> None:
    port = Handler.config["port"]
    ThreadingHTTPServer(("", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
