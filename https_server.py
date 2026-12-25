"""
Project 1 - Simple HTTPS server (Python standard library only).

Run:
    python https_server.py
Then test from another terminal:
    curl --cacert cert.pem https://localhost:8443/
    curl --cacert cert.pem https://localhost:8443/status
"""
import http.server
import json
import ssl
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
        # Log who connected and what they asked for (a first step towards "auditability")
        print(f"[{datetime.now().isoformat()}] {self.client_address[0]} GET {self.path}")
        if self.path == "/":
            self._send_json(200, {"message": "Hello over HTTPS!"})
        elif self.path == "/status":
            self._send_json(200, {"device": "demo-device-01", "status": "online"})
        else:
            self._send_json(404, {"error": "not found"})


def main():
    server = http.server.HTTPServer((HOST, PORT), Handler)

    # This is the part that turns HTTP into HTTPS: wrap the TCP socket with TLS
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(certfile="cert.pem", keyfile="key.pem")
    server.socket = context.wrap_socket(server.socket, server_side=True)

    print(f"HTTPS server running on https://{HOST}:{PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()
