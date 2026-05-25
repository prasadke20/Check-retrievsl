import unittest

from app.search import ProductSearchEngine, detect_language


class ProductSearchEngineTest(unittest.TestCase):
    def setUp(self) -> None:
        self.engine = ProductSearchEngine()

    def assert_top_product(self, query: str, expected_product_id: str) -> None:
        payload = self.engine.search(query, limit=3)
        self.assertGreater(payload["count"], 0, query)
        self.assertEqual(payload["products"][0]["id"], expected_product_id, payload["products"])

    def test_retrieves_english_product_query(self) -> None:
        self.assert_top_product("wireless bluetooth headphones", "wireless-headphones-sonic")

    def test_retrieves_hindi_product_query(self) -> None:
        self.assert_top_product("दौड़ने के जूते", "running-shoes-airstride")

    def test_retrieves_hindi_kitchen_query(self) -> None:
        self.assert_top_product("दाल के लिए प्रेशर कुकर", "pressure-cooker-steelpro")

    def test_retrieves_mixed_language_query(self) -> None:
        self.assert_top_product("office laptop बैग", "travel-backpack-35l")

    def test_detects_query_language(self) -> None:
        self.assertEqual(detect_language("running shoes"), "en")
        self.assertEqual(detect_language("रनिंग शूज"), "hi")
        self.assertEqual(detect_language("running शूज"), "mixed")

    def test_empty_query_returns_featured_products(self) -> None:
        payload = self.engine.search("", limit=4)
        self.assertEqual(payload["count"], 4)
        self.assertEqual(payload["model"], "featured-catalog")


if __name__ == "__main__":
    unittest.main()

