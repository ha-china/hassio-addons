"""The web UI, shown in Home Assistant through ingress, and its JSON API."""

import json
import logging
import mimetypes
import os
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

log = logging.getLogger(__name__)

STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
# Home Assistant's ingress proxy
INGRESS_CLIENT = "172.30.32.2"
CLIENT_PATH = re.compile(r"^/api/clients/([0-9a-fA-F:-]{17})(/kick)?$")


class Handler(BaseHTTPRequestHandler):
    router = None
    allowed_clients = (INGRESS_CLIENT,)
    server_version = "WiFiRouter"

    def log_message(self, fmt, *args):
        log.debug(f"web: {self.address_string()} {fmt % args}")

    def _allowed(self):
        if self.allowed_clients and self.client_address[0] not in self.allowed_clients:
            self._send(403, {"error": "only through Home Assistant"})
            return False
        return True

    def _send(self, status, body, content_type="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def _body(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length > 65536:
            raise ValueError("request too large")
        data = json.loads(self.rfile.read(length) or b"{}")
        if not isinstance(data, dict):
            raise ValueError("expected a JSON object")
        return data

    def do_GET(self):
        if not self._allowed():
            return
        path = self.path.split("?")[0]
        if path == "/api/state":
            return self._send(200, self.router.state())
        if path == "/":
            path = "/index.html"
        name = os.path.normpath(path.lstrip("/"))
        file = os.path.join(STATIC_DIR, name)
        if name.startswith("..") or not os.path.isfile(file):
            return self._send(404, {"error": "not found"})
        with open(file, "rb") as f:
            content_type = mimetypes.guess_type(file)[0] or "application/octet-stream"
            self._send(200, f.read(), content_type)

    def do_POST(self):
        if not self._allowed():
            return
        match = CLIENT_PATH.match(self.path.split("?")[0])
        if not match:
            return self._send(404, {"error": "not found"})
        try:
            if match.group(2):
                ok = self.router.kick(match.group(1))
                return self._send(200 if ok else 409, {"ok": ok})
            changed = self.router.update_client(match.group(1), self._body())
            return self._send(200, {"changed": changed})
        except ValueError as err:
            return self._send(400, {"error": str(err)})
        except OSError as err:
            return self._send(503, {"error": f"access point not reachable: {err}"})

    def do_DELETE(self):
        if not self._allowed():
            return
        match = CLIENT_PATH.match(self.path.split("?")[0])
        if not match or match.group(2):
            return self._send(404, {"error": "not found"})
        try:
            self.router.forget(match.group(1))
        except ValueError as err:
            return self._send(400, {"error": str(err)})
        return self._send(200, {"ok": True})


def serve(router, host, port, allowed_clients=(INGRESS_CLIENT,)):
    """Start the server in a thread; returns it."""
    handler = type("BoundHandler", (Handler,), {"router": router, "allowed_clients": allowed_clients})
    server = ThreadingHTTPServer((host, port), handler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    log.info(f"Web UI on {host}:{port}")
    return server
