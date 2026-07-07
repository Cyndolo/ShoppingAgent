from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.cart.router import router as cart_router
from app.catalog.router import router as catalog_router
from app.shared.errors import register_error_handlers


def create_app() -> FastAPI:
    app = FastAPI(
        title="Shopping Agent Tool Layer",
        version="0.1.0",
        description="MVP tools for product search, product details, and cart management.",
    )
    register_error_handlers(app)

    @app.get("/health", tags=["health"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(catalog_router)
    app.include_router(cart_router)
    app.mount("/ui", StaticFiles(directory="manual_ui", html=True), name="manual-ui")
    return app


app = create_app()
