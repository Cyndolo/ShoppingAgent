# Shopping Agent Tool Layer

This project implements the tool layer for an AI shopping agent using FastAPI. It provides APIs for product search, product details, shopping cart management, and lightweight product recommendations, with a modular design that makes it easy to extend in the future.

The service loads products from data/catalog.json and normalizes the catalog at startup, handling common edge cases such as string prices, missing prices, unavailable products, and inconsistent records. Cart operations validate product availability, pricing, and stock before calculating totals, and all errors follow a consistent, agent-friendly format.

Search combines token-based keyword matching, field-weighted ranking, lightweight semantic query expansion, and attribute filters to return more relevant results. Recommendations use a simple rule-based scorer based on product category, tags, semantic relationships, availability, rating, and review count. Both the search and recommendation layers are designed to be easily upgraded to embedding-based implementations without changing the public API.

## Running

Install the project with development dependencies from the project root.

```bash
pip install -e ".[dev]"
```

Start the API server.

```bash
uvicorn app.main:app --reload
```

The API will run at `http://127.0.0.1:8000`. The generated API docs are available at `http://127.0.0.1:8000/docs`. The optional manual test UI is available at `http://127.0.0.1:8000/ui/`.

## Optional Embeddings

The project works without embedding dependencies. If `sentence-transformers` and its local dependencies are installed, search and recommendations can optionally use the `all-MiniLM-L6-v2` model as an extra scoring layer. Product embedding text includes the product name, category, description, and tags. Embeddings are cached locally in `data/catalog_embeddings.json`.

To enable the optional embedding path, install `sentence-transformers` in the same environment.

```bash
pip install sentence-transformers
```

No vector database is used. If `sentence-transformers`, the model, cache access, or embedding generation fails for any reason, the app automatically falls back to the rule-based semantic search and rule-based recommendations.

## API

The health endpoint is `GET /health`.

Product search is `GET /products/search`. It supports `q`, `category`, `market_id`, `language`, `color`, `size`, `brand`, `available_only`, `min_price`, `max_price`, `limit`, and `offset`. An example is `GET /products/search?q=hoodie&color=black&market_id=us`.

Product details are available at `GET /products/{product_id}`.

Product recommendations are available at `GET /products/{product_id}/recommendations`.

Cart creation is `POST /carts`. Cart lookup is `GET /carts/{cart_id}`. Add an item with `POST /carts/{cart_id}/items`. Update an item quantity with `PATCH /carts/{cart_id}/items/{product_id}`. Remove an item with `DELETE /carts/{cart_id}/items/{product_id}`. Cart recommendations are available at `GET /carts/{cart_id}/recommendations`.

## Testing

Run the test suite from the project root.

```bash
pytest
```
