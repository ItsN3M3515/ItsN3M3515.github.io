#!/usr/bin/env python3
"""Local preview: loopback only, no-store, reloads the open tab when a file changes.

Usage: python3 tools/preview.py [port]   (default 8780)
The reload snippet is added by this server only; the published files never contain it.
"""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
RELOAD = b"""<script>
(() => { let last = null;
  setInterval(async () => {
    try { const r = await fetch('/__version', {cache: 'no-store'}); const v = await r.text();
      if (last !== null && v !== last) location.reload(); last = v; } catch (e) {}
  }, 1000); })();
</script>"""


def version():
    files = (p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts)
    return str(max((p.stat().st_mtime_ns for p in files), default=0))


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/__version":
            return self._send(version().encode(), "text/plain")
        if path.endswith("/"):
            path += "index.html"
        target = (ROOT / path.lstrip("/")).resolve()
        if path.endswith(".html") and target.is_relative_to(ROOT) and target.is_file():
            body = target.read_bytes().replace(b"</body>", RELOAD + b"\n</body>", 1)
            return self._send(body, "text/html; charset=utf-8")
        return super().do_GET()

    def _send(self, body, ctype):
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8780
    print(f"http://127.0.0.1:{port}/")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
