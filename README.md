# Check Retrieval

A small bilingual e-commerce product retrieval demo. Shoppers can search in English,
Hindi, or mixed language and receive ranked product cards from a catalog.

## What is included

- A styled web UI at `/`
- Search API endpoints:
  - `POST /api/search` with JSON body `{ "query": "दौड़ने के जूते", "limit": 8 }`
  - `GET /api/search?q=wireless%20headphones&limit=8`
  - `GET /api/products`
  - `GET /api/health`
- A bilingual catalog with English/Hindi names, descriptions, tags and aliases
- Local hybrid retrieval using phrase matches, weighted bilingual terms, query expansion
  and typo-tolerant matching
- Optional hosted multilingual embedding support using OpenAI embeddings when
  `OPENAI_API_KEY` is available

## Run locally

This app uses only the Python standard library by default.

```bash
python3 -m app.server
```

Open `http://localhost:8000`.

## Search API

```bash
curl -X POST http://localhost:8000/api/search \
  -H "Content-Type: application/json" \
  -d '{"query":"प्रेशर कुकर", "limit":5}'
```

Example response:

```json
{
  "query": "प्रेशर कुकर",
  "language": "hi",
  "model": "local-hybrid-bilingual",
  "count": 1,
  "products": [
    {
      "id": "pressure-cooker-steelpro",
      "name_en": "SteelPro Pressure Cooker 5L",
      "name_hi": "स्टीलप्रो प्रेशर कुकर 5 लीटर",
      "score": 42,
      "reasons": ["exact phrase", "matched प्रेशर, कुकर"]
    }
  ]
}
```

## Optional embedding model

For stronger semantic matching, set an OpenAI key before starting the server. The
default model is `text-embedding-3-small`, which supports multilingual retrieval.

```bash
export OPENAI_API_KEY=...
export SEARCH_EMBEDDING_MODEL=text-embedding-3-small
python3 -m app.server
```

Set `SEARCH_EMBEDDING_PROVIDER=none` to force the local hybrid retriever.

## Test

```bash
python3 -m unittest discover -s tests
```
