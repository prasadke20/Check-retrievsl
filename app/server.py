from __future__ import annotations

import json
import mimetypes
import os
import posixpath
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse

from app.catalog import PRODUCT_CATALOG
from app.search import ProductSearchEngine


ROOT_DIR = Path(__file__).resolve().parent
STATIC_DIR = ROOT_DIR / "static"
SEARCH_ENGINE = ProductSearchEngine(PRODUCT_CATALOG)


class ProductSearchHandler(BaseHTTPRequestHandler):
    server_version = "BilingualProductSearch/1.0"

    def do_OPTIONS(self) -> None:
        self._send_empty(HTTPStatus.NO_CONTENT)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/health":
            self._send_json({"status": "ok", "model": SEARCH_ENGINE.model_name})
            return
        if parsed.path == "/api/products":
            self._send_json({"products": [product.to_public_dict() for product in PRODUCT_CATALOG]})
            return
        if parsed.path == "/api/search":
            params = parse_qs(parsed.query)
            query = params.get("q", [""])[0]
            limit = _safe_int(params.get("limit", ["8"])[0], default=8)
            self._send_json(SEARCH_ENGINE.search(query, limit=limit))
            return
        self._serve_static(parsed.path)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/api/search":
            self._send_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)
            return

        payload = self._read_json_body()
        query = str(payload.get("query", ""))
        limit = _safe_int(payload.get("limit", 8), default=8)
        self._send_json(SEARCH_ENGINE.search(query, limit=limit))

    def log_message(self, format: str, *args: Any) -> None:
        if os.getenv("QUIET_HTTP_LOGS") == "1":
            return
        super().log_message(format, *args)

    def _read_json_body(self) -> dict[str, Any]:
        length = _safe_int(self.headers.get("Content-Length", 0), default=0)
        if length <= 0:
            return {}
        body = self.rfile.read(length).decode("utf-8")
        try:
            parsed = json.loads(body)
        except json.JSONDecodeError:
            return {}
        return parsed if isinstance(parsed, dict) else {}

    def _serve_static(self, request_path: str) -> None:
        safe_path = posixpath.normpath(unquote(request_path)).lstrip("/")
        file_path = STATIC_DIR / (safe_path or "index.html")
        if file_path.is_dir():
            file_path = file_path / "index.html"
        try:
            file_path.resolve().relative_to(STATIC_DIR.resolve())
        except ValueError:
            self._send_json({"error": "Forbidden"}, status=HTTPStatus.FORBIDDEN)
            return
        if not file_path.exists():
            self._send_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)
            return

        content_type = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
        data = file_path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self._send_common_headers(content_type)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _send_json(self, payload: dict[str, Any], status: HTTPStatus = HTTPStatus.OK) -> None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self._send_common_headers("application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _send_empty(self, status: HTTPStatus) -> None:
        self.send_response(status)
        self._send_common_headers("text/plain")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def _send_common_headers(self, content_type: str) -> None:
        self.send_header("Content-Type", content_type)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-store")


def _safe_int(value: object, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def run() -> None:
    host = os.getenv("HOST", "0.0.0.0")
    port = _safe_int(os.getenv("PORT", "8000"), default=8000)
    httpd = ThreadingHTTPServer((host, port), ProductSearchHandler)
    print(f"Serving bilingual product search on http://{host}:{port}")
    print("Endpoint: POST /api/search with {'query': 'wireless headphones'}")
    httpd.serve_forever()


if __name__ == "__main__":
    run()

