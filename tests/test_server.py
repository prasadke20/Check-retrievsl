import json
import threading
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

from app.server import ProductSearchHandler


class ProductSearchEndpointTest(unittest.TestCase):
    def test_post_search_endpoint_returns_products(self) -> None:
        server = ThreadingHTTPServer(("127.0.0.1", 0), ProductSearchHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)

        url = f"http://127.0.0.1:{server.server_port}/api/search"
        request = urllib.request.Request(
            url,
            data=json.dumps({"query": "प्रेशर कुकर", "limit": 3}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with urllib.request.urlopen(request, timeout=3) as response:
            payload = json.loads(response.read().decode("utf-8"))

        self.assertEqual(response.status, 200)
        self.assertEqual(payload["products"][0]["id"], "pressure-cooker-steelpro")


if __name__ == "__main__":
    unittest.main()

