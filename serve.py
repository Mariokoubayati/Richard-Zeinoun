"""Serve the unchanged exported public files. Python standard library only."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import sys

root = Path(__file__).resolve().parent / "website" / "dist"
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
print(f"Richard Zeinoun: http://localhost:{port}/", flush=True)
try:
    ThreadingHTTPServer(("127.0.0.1", port), partial(SimpleHTTPRequestHandler, directory=str(root))).serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
