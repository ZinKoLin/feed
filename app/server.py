"""Tiny stdlib static server for dist/ (local test / cheap VPS).

Usage: python -m app.server   (env: SKLIVE_FEED_PORT, SKLIVE_FEED_OUT)
"""
from __future__ import annotations

import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()


def main() -> None:
    out_dir = Path(os.environ.get("SKLIVE_FEED_OUT", ROOT / "dist"))
    port = int(os.environ.get("SKLIVE_FEED_PORT", "8000"))
    handler = partial(Handler, directory=str(out_dir))
    server = ThreadingHTTPServer(("127.0.0.1", port), handler)
    print(f"serving {out_dir} at http://127.0.0.1:{port}/ (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
