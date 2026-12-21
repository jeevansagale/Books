#!/usr/bin/env python3
"""Loopback-only HTTP request/response demo. Never binds to a LAN interface."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from urllib.request import urlopen

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"CYBER_LAB_HTTP_OK\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Lab-Only", "true")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        # Keep deterministic output for the saved demonstration.
        pass

server = HTTPServer(("127.0.0.1", 0), Handler)
thread = Thread(target=server.serve_forever, daemon=True)
thread.start()
url = f"http://127.0.0.1:{server.server_port}/health"
with urlopen(url, timeout=3) as response:
    body = response.read().decode().strip()
    print("Request:", f"GET /health HTTP/1.1 to 127.0.0.1:{server.server_port}")
    print("Status:", response.status)
    print("Content-Type:", response.headers.get("Content-Type"))
    print("X-Lab-Only:", response.headers.get("X-Lab-Only"))
    print("Body:", body)
    assert response.status == 200 and body == "CYBER_LAB_HTTP_OK"
server.shutdown()
server.server_close()
thread.join(timeout=1)
print("Loopback HTTP assertions: PASS")
