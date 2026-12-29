"""Says hello, and how often it did. It needs nothing but Python."""

import os
import signal
import sys
from datetime import datetime
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

VERSION = os.environ.get("OLI_APP_VERSION", "not packaged")
COUNT = Path(os.environ.get("HELLO_FILES", "/data")) / "count"
PAGE = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hello World</title>
<style>
  :root {{ color-scheme: light dark; font: 1.125rem/1.5 system-ui, sans-serif }}
  body {{ display: grid; place-content: center; min-height: 100vh; margin: 0 1.5rem }}
  h1 {{ font-size: clamp(2.5rem, 10vw, 5rem); line-height: 1.1; margin: 0 }}
</style>
<h1>{greeting}, world!</h1>
<p>Said {count} times by version {version}.</p>
</html>
"""


def count_visit(file: Path) -> int:
    """Return how often the page was opened, this time included."""
    count = int(file.read_text()) + 1 if file.exists() else 1
    new = file.with_suffix(".new")
    new.write_text(str(count))
    new.replace(file)  # Either the old number or the new one survives a power cut.
    return count


def greet(hour: int) -> str:
    if 5 <= hour < 12:
        return "Good morning"
    return "Good afternoon" if 12 <= hour < 18 else "Good evening"


def write_page(greeting: str, count: int, version: str) -> str:
    return PAGE.format(greeting=greeting, count=count, version=escape(version))


class Hello(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path != "/":
            self.send_error(404)
            return
        content = write_page(greet(datetime.now().hour), count_visit(COUNT), VERSION).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)


if __name__ == "__main__":
    # The first program in a container has to listen for this itself.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit())
    HTTPServer(("", 8000), Hello).serve_forever()
