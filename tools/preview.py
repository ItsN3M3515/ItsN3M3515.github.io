#!/usr/bin/env python3
"""Local preview: loopback only, no-store, reloads the open tab when a file changes.

Usage: python3 tools/preview.py [port]   (default 8780)
The reload snippet is added by this server only; the published files never contain it.
"""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PORT = 8780
RELOAD = b"""<script>
(() => {
  let last = null;
  async function reloadWhenChanged() {
    try {
      const response = await fetch('/__version', {cache: 'no-store'});
      const version = await response.text();
      if (last !== null && version !== last) location.reload();
      last = version;
    } catch (error) {}  // the server is restarting
  }
  setInterval(reloadWhenChanged, 1000);
})();
</script>"""


def version():
    """The time of the latest change to any file of the site."""
    files = (path for path in ROOT.rglob("*") if path.is_file() and ".git" not in path.parts)
    return str(max((path.stat().st_mtime_ns for path in files), default=0))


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

    def _send(self, body, content_type):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PORT
    print(f"http://127.0.0.1:{port}/")
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
