from __future__ import annotations

import json
import math
import os
import re
import time
import urllib.error
import urllib.request
from collections import Counter
from dataclasses import dataclass
from functools import cached_property
from typing import Iterable

from app.catalog import PRODUCT_CATALOG, Product


DEVANAGARI_RE = re.compile(r"[\u0900-\u097F]")
TOKEN_RE = re.compile(r"[\w\u0900-\u097F]+", re.UNICODE)

ENGLISH_STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "best",
    "buy",
    "can",
    "for",
    "get",
    "give",
    "i",
    "in",
    "is",
    "me",
    "need",
    "of",
    "on",
    "please",
    "show",
    "the",
    "to",
    "under",
    "with",
}

HINDI_STOPWORDS = {
    "और",
    "एक",
    "का",
    "की",
    "के",
    "को",
    "लिए",
    "में",
    "मुझे",
    "वाला",
    "वाली",
    "से",
    "है",
}

QUERY_EXPANSIONS = {
    "phone": ("mobile", "smartphone", "फोन", "मोबाइल", "स्मार्टफोन"),
    "mobile": ("phone", "smartphone", "फोन", "मोबाइल"),
    "smartphone": ("phone", "mobile", "स्मार्टफोन", "मोबाइल"),
    "फोन": ("phone", "mobile", "smartphone", "मोबाइल"),
    "मोबाइल": ("mobile", "phone", "smartphone", "फोन"),
    "shoes": ("running", "sneakers", "जूते", "शूज", "स्पोर्ट्स"),
    "sneakers": ("shoes", "running", "जूते", "शूज"),
    "जूते": ("shoes", "running", "sports", "शूज"),
    "शूज": ("shoes", "running", "sports", "जूते"),
    "cooker": ("pressure", "kitchen", "कुकर", "प्रेशर"),
    "कुकर": ("cooker", "pressure", "प्रेशर", "रसोई"),
    "headphones": ("bluetooth", "wireless", "audio", "हेडफोन", "वायरलेस"),
    "headset": ("headphones", "earphones", "हेडफोन"),
    "हेडफोन": ("headphones", "bluetooth", "wireless", "वायरलेस"),
    "laptop": ("computer", "notebook", "office", "study", "लैपटॉप", "कंप्यूटर"),
    "लैपटॉप": ("laptop", "computer", "notebook", "कंप्यूटर"),
    "kurta": ("cotton", "ethnic", "कुर्ता", "सूती"),
    "कुर्ता": ("kurta", "cotton", "ethnic", "सूती"),
    "backpack": ("bag", "travel", "laptop", "बैकपैक", "बैग"),
    "bag": ("backpack", "travel", "बैग", "बैकपैक"),
    "बैग": ("bag", "backpack", "बैकपैक"),
    "sunscreen": ("spf", "face", "skin", "सनस्क्रीन", "धूप"),
    "सनस्क्रीन": ("sunscreen", "spf", "face", "धूप"),
    "rice": ("basmati", "biryani", "चावल", "बासमती"),
    "चावल": ("rice", "basmati", "biryani", "बासमती"),
    "mixer": ("grinder", "blender", "mixie", "मिक्सर", "ग्राइंडर"),
    "grinder": ("mixer", "blender", "मिक्सर", "ग्राइंडर"),
    "मिक्सर": ("mixer", "grinder", "mixie", "ग्राइंडर"),
    "yoga": ("mat", "fitness", "exercise", "योग", "मैट"),
    "योग": ("yoga", "mat", "fitness", "मैट"),
    "bottle": ("water", "steel", "flask", "बोतल", "पानी"),
    "बोतल": ("bottle", "water", "steel", "पानी"),
}


def normalize_text(text: str) -> str:
    return " ".join(TOKEN_RE.findall(text.casefold()))


def tokenize(text: str) -> list[str]:
    tokens = TOKEN_RE.findall(text.casefold())
    return [
        token
        for token in tokens
        if token not in ENGLISH_STOPWORDS and token not in HINDI_STOPWORDS
    ]


def detect_language(text: str) -> str:
    devanagari_count = len(DEVANAGARI_RE.findall(text))
    latin_count = sum(char.isascii() and char.isalpha() for char in text)
    if devanagari_count and latin_count:
        return "mixed"
    if devanagari_count:
        return "hi"
    return "en"


def cosine_similarity(left: list[float], right: list[float]) -> float:
    if not left or not right or len(left) != len(right):
        return 0.0
    dot = sum(a * b for a, b in zip(left, right))
    left_norm = math.sqrt(sum(a * a for a in left))
    right_norm = math.sqrt(sum(b * b for b in right))
    if not left_norm or not right_norm:
        return 0.0
    return dot / (left_norm * right_norm)


@dataclass(frozen=True)
class SearchResult:
    product: Product
    score: float
    reasons: tuple[str, ...]

    def to_public_dict(self) -> dict[str, object]:
        data = self.product.to_public_dict()
        data["score"] = round(self.score, 4)
        data["reasons"] = self.reasons
        return data


class OpenAIEmbeddingClient:
    """Small urllib-based client to avoid forcing a dependency for hosted embeddings."""

    def __init__(self) -> None:
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        self.model = os.getenv("SEARCH_EMBEDDING_MODEL", "text-embedding-3-small")
        self.timeout = float(os.getenv("SEARCH_EMBEDDING_TIMEOUT_SECONDS", "5"))

    @property
    def enabled(self) -> bool:
        return bool(self.api_key) and os.getenv("SEARCH_EMBEDDING_PROVIDER", "openai") != "none"

    def embed(self, text: str) -> list[float]:
        if not self.enabled:
            return []
        payload = json.dumps({"model": self.model, "input": text}).encode("utf-8")
        request = urllib.request.Request(
            "https://api.openai.com/v1/embeddings",
            data=payload,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                body = json.loads(response.read().decode("utf-8"))
        except (TimeoutError, urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError):
            return []
        return body.get("data", [{}])[0].get("embedding", [])


class ProductSearchEngine:
    def __init__(self, products: Iterable[Product] = PRODUCT_CATALOG) -> None:
        self.products = tuple(products)
        self.embedding_client = OpenAIEmbeddingClient()
        self._embedding_cache: dict[str, list[float]] = {}

    @cached_property
    def product_documents(self) -> dict[str, str]:
        return {product.id: self._product_document(product) for product in self.products}

    @cached_property
    def weighted_tokens(self) -> dict[str, Counter[str]]:
        return {product.id: self._weighted_product_tokens(product) for product in self.products}

    @property
    def model_name(self) -> str:
        if self.embedding_client.enabled:
            return f"openai/{self.embedding_client.model} + local-hybrid"
        return "local-hybrid-bilingual"

    def search(self, query: str, limit: int = 8) -> dict[str, object]:
        started_at = time.perf_counter()
        clean_query = normalize_text(query)
        query_tokens = tokenize(query)
        if not query_tokens or clean_query in {"popular products", "featured products"}:
            featured = sorted(self.products, key=lambda product: product.rating, reverse=True)
            limited_featured = featured[: max(1, min(limit, 24))]
            return {
                "query": query,
                "language": detect_language(query),
                "model": "featured-catalog",
                "latency_ms": round((time.perf_counter() - started_at) * 1000, 2),
                "count": len(limited_featured),
                "products": [
                    SearchResult(product=product, score=product.rating * 10, reasons=("featured",)).to_public_dict()
                    for product in limited_featured
                ],
            }
        expanded_tokens = self._expand_tokens(query_tokens)
        query_embedding = self.embedding_client.embed(clean_query) if clean_query else []

        scored = [
            self._score_product(product, clean_query, query_tokens, expanded_tokens, query_embedding)
            for product in self.products
        ]
        results = sorted((result for result in scored if result.score > 0), key=lambda item: item.score, reverse=True)
        limited = results[: max(1, min(limit, 24))]
        return {
            "query": query,
            "language": detect_language(query),
            "model": self.model_name if query_embedding else "local-hybrid-bilingual",
            "latency_ms": round((time.perf_counter() - started_at) * 1000, 2),
            "count": len(limited),
            "products": [result.to_public_dict() for result in limited],
        }

    def _score_product(
        self,
        product: Product,
        clean_query: str,
        query_tokens: list[str],
        expanded_tokens: list[str],
        query_embedding: list[float],
    ) -> SearchResult:
        token_weights = self.weighted_tokens[product.id]
        document = self.product_documents[product.id]
        reasons: list[str] = []

        exact_phrase_score = 0.0
        if clean_query and clean_query in document:
            exact_phrase_score = 10.0
            reasons.append("exact phrase")

        token_score = 0.0
        matched_tokens: list[str] = []
        for token in expanded_tokens:
            weight = token_weights.get(token, 0)
            if weight:
                token_score += weight
                matched_tokens.append(token)

        coverage_score = 0.0
        if query_tokens:
            covered = sum(1 for token in query_tokens if token in token_weights)
            coverage_score = 8.0 * (covered / len(query_tokens))
            if covered:
                reasons.append("matched " + ", ".join(query_tokens[:3]))

        fuzzy_score = self._fuzzy_score(query_tokens, token_weights)
        if fuzzy_score:
            reasons.append("similar terms")

        local_score = exact_phrase_score + token_score + coverage_score + fuzzy_score
        semantic_score = 0.0
        if query_embedding:
            product_embedding = self._embed_product(product)
            semantic_score = max(0.0, cosine_similarity(query_embedding, product_embedding)) * 30.0
            if semantic_score:
                reasons.append("semantic model")

        combined_score = local_score + semantic_score
        if not reasons and matched_tokens:
            reasons.append("related terms")
        return SearchResult(product=product, score=combined_score, reasons=tuple(dict.fromkeys(reasons))[:3])

    def _embed_product(self, product: Product) -> list[float]:
        if product.id not in self._embedding_cache:
            self._embedding_cache[product.id] = self.embedding_client.embed(self.product_documents[product.id])
        return self._embedding_cache[product.id]

    def _expand_tokens(self, tokens: list[str]) -> list[str]:
        expanded: list[str] = []
        for token in tokens:
            expanded.append(token)
            expanded.extend(QUERY_EXPANSIONS.get(token, ()))
        return list(dict.fromkeys(expanded))

    def _product_document(self, product: Product) -> str:
        parts = (
            product.name_en,
            product.name_hi,
            product.description_en,
            product.description_hi,
            product.category,
            " ".join(product.tags_en),
            " ".join(product.tags_hi),
            " ".join(product.aliases_en),
            " ".join(product.aliases_hi),
        )
        return normalize_text(" ".join(parts))

    def _weighted_product_tokens(self, product: Product) -> Counter[str]:
        weighted: Counter[str] = Counter()
        weighted.update({token: 5 for token in tokenize(product.name_en + " " + product.name_hi)})
        weighted.update({token: 4 for token in tokenize(" ".join(product.aliases_en + product.aliases_hi))})
        weighted.update({token: 3 for token in tokenize(" ".join(product.tags_en + product.tags_hi))})
        weighted.update({token: 2 for token in tokenize(product.category)})
        weighted.update({token: 1 for token in tokenize(product.description_en + " " + product.description_hi)})
        return weighted

    def _fuzzy_score(self, query_tokens: list[str], token_weights: Counter[str]) -> float:
        if not query_tokens:
            return 0.0
        score = 0.0
        known_tokens = tuple(token_weights)
        for query_token in query_tokens:
            if len(query_token) < 4:
                continue
            for known_token in known_tokens:
                if abs(len(query_token) - len(known_token)) > 3:
                    continue
                if _similarity(query_token, known_token) >= 0.84:
                    score += min(token_weights[known_token], 3)
                    break
        return score


def _similarity(left: str, right: str) -> float:
    if left == right:
        return 1.0
    common = Counter(left) & Counter(right)
    overlap = sum(common.values()) * 2 / (len(left) + len(right))
    prefix = 0.12 if left[:3] == right[:3] else 0.0
    return min(1.0, overlap + prefix)

