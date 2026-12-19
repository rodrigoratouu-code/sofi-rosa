#!/usr/bin/env python3
"""Abre sofi en Google Chrome y sirve la página solo en el equipo local."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from subprocess import Popen
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
PORT = 4173
FILES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/index.html": ("index.html", "text/html; charset=utf-8"),
    "/sofi.webp": ("sofi.webp", "image/webp"),
    "/sofi.jpg": ("sofi.jpg", "image/jpeg"),
}


class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        if path not in FILES:
            self.send_error(404)
            return
        name, mime = FILES[path]
        data = (ROOT / name).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    do_HEAD = do_GET


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", PORT), Page) as server:
        url = f"http://localhost:{PORT}/"
        print(f"sofi · {url} · Ctrl+C para detener el servidor", flush=True)
        Popen(["google-chrome", url])
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
