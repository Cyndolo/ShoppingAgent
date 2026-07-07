# Shopping Agent Tool Layer

This project is a small FastAPI tool layer for an AI shopping agent. It loads a JSON catalog, normalizes product data, supports product search and product details, manages an in-memory cart, calculates cart totals, and provides lightweight recommendations. The implementation is intentionally modular so catalog search, cart storage, semantic search, embeddings, and recommendations can be extended or replaced later without rewriting the API layer.

The catalog is loaded from `data/catalog.json`. Prices are normalized when the catalog is loaded, including numeric strings such as `"129.00"`, while missing prices are kept as `null`. Cart operations validate that products exist, are available, have a price, and have enough stock. Error responses are structured for agent use with an `error.code`, `error.message`, and `error.details`.

Search supports exact token matching, field-weighted scoring, rule-based semantic matching, and rule-based attribute filters. Product name matches are weighted highest, then category, then description and tags. Stopwords such as `i`, `need`, `want`, `looking`, `for`, `a`, `the`, `show`, `find`, and `please` are ignored for semantic search. Queries such as `white tee` and `black hoodie` still work as exact searches, while queries such as `i need sweater for winter`, `something warm`, and `cold weather clothes` can return warm products like sweaters, hoodies, wool beanies, jackets, flannel overshirts, merino, cashmere, fleece, and down-related items.

Recommendations use a simple rule-based system by default. The recommender scores products by shared tags, same category, product type, semantic related terms, availability, rating, and review count. Product recommendations exclude the seed product, and cart recommendations exclude products already in the cart. Warm products recommend other winter-related products, tees recommend jeans, chinos, jackets, and sneakers, bags recommend travel accessories, and candles recommend mugs, blankets, and home items.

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
