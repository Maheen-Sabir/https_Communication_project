
"""
Project 1 - Simple HTTP server (Python standard library only).

Run:
    python3 https_server.py

Then test from another terminal:
    curl http://localhost:8443/
    curl http://localhost:8443/status
"""

import http.server
import json
from datetime import datetime

HOST = "localhost"
PORT = 8443


class Handler(http.server.BaseHTTPRequestHandler):
    def _send_json(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        print(f"[{datetime.now().isoformat()}] {self.client_address[0]} GET {self.path}")

        if self.path == "/":
            self._send_json(200, {"message": "Hello over HTTP!"})
        elif self.path == "/status":
            self._send_json(200, {
                "device": "demo-device-01",
                "status": "online"
            })
        else:
            self._send_json(404, {"error": "not found"})


def main():
    server = http.server.HTTPServer((HOST, PORT), Handler)

    print(f"HTTP server running on http://{HOST}:{PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()
