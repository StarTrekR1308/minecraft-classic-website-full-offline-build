#!/usr/bin/env python3
import argparse
import http.server
import json
import os
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DL_DIR = ROOT / "127.0.0.1_8081" / "dl"
ASSETS_DIR = DL_DIR / "assets"
GAME_JS_PATH = "/f6vFl0Es8foI.net/assets/js/BVewp392e4F5.js"
BACKEND_URL = b"https://9p1bb7fwdf.execute-api.us-east-1.amazonaws.com/prod"

HTML_FILE = None
GAME_JS_FILE = None


def find_game_html():
    exact = DL_DIR / "url=https%3A%2F%2Fclassic.minecraft.net%2F&desktop=true.html"
    if exact.is_file():
        return exact
    candidates = sorted(DL_DIR.glob("*.html"))
    if candidates:
        return candidates[0]
    raise SystemExit(f"Game HTML not found in {DL_DIR}")


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def _send(self, data, content_type):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    def _send_json(self, obj):
        self._send(json.dumps(obj).encode("utf-8"), "application/json")

    def _send_path(self, path, content_type, transform=None):
        data = Path(path).read_bytes()
        if transform is not None:
            data = transform(data)
        self._send(data, content_type)

    def _host_base(self):
        host = self.headers.get("Host")
        if host:
            return f"http://{host}".encode("ascii", "ignore")
        return f"http://127.0.0.1:{self.server.server_address[1]}".encode("ascii")

    def do_GET(self):
        path = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path)

        if path == "/game/multiplayer-enabled":
            return self._send_json({"multiplayerEnabled": "false"})

        if path == "/game" or path.startswith("/game/"):
            return self._send_json({})

        if path in ("/", "/index.html"):
            return self._send_path(HTML_FILE, "text/html; charset=utf-8")

        if path == GAME_JS_PATH:
            base = self._host_base()
            return self._send_path(
                GAME_JS_FILE,
                "application/javascript",
                lambda data: data.replace(BACKEND_URL, base),
            )

        if path.startswith("/assets/"):
            rel = path[len("/assets/"):]
            target = (ASSETS_DIR / rel).resolve()
            assets_root = ASSETS_DIR.resolve()
            if str(target).startswith(str(assets_root) + os.sep) and target.is_file():
                content_type = self.guess_type(str(target)) or "application/octet-stream"
                return self._send_path(target, content_type)

        return super().do_GET()

    def do_HEAD(self):
        path = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path)
        if (
            path in ("/", "/index.html", GAME_JS_PATH)
            or path == "/game"
            or path.startswith("/game/")
            or path.startswith("/assets/")
        ):
            return self.do_GET()
        return super().do_HEAD()

    def do_PUT(self):
        path = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path)
        if path == "/game" or path.startswith("/game/"):
            return self._send_json({})
        self.send_error(404)

    def do_POST(self):
        path = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path)
        if path == "/game" or path.startswith("/game/"):
            return self._send_json({})
        self.send_error(404)


def main():
    parser = argparse.ArgumentParser(
        description="Serve the offline Minecraft Classic copy on localhost."
    )
    parser.add_argument(
        "--port", type=int, default=8123, help="port to listen on (default: 8123)"
    )
    args = parser.parse_args()

    global HTML_FILE, GAME_JS_FILE
    HTML_FILE = find_game_html()
    GAME_JS_FILE = ROOT / GAME_JS_PATH.lstrip("/")

    if not GAME_JS_FILE.is_file():
        raise SystemExit(f"Game bundle not found: {GAME_JS_FILE}")
    if not ASSETS_DIR.is_dir():
        raise SystemExit(f"Assets folder not found: {ASSETS_DIR}")

    server = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), Handler)

    print("Minecraft Classic offline server")
    print(f"Open http://127.0.0.1:{args.port}/")
    print("Press Ctrl+C to stop.")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
