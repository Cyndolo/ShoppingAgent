# Manual Test UI

Optional static UI for exercising the MVP endpoints during development. It supports product search/details, cart creation, add to cart, cart PATCH quantity updates, DELETE item removal, and cart totals.

Run the FastAPI app and open:

```text
http://127.0.0.1:8000/ui
```

This folder is intentionally separate from the tool layer. The API contract lives under `/products` and `/carts`.
