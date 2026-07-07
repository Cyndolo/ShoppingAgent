from functools import lru_cache
from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from app.cart.models import CartItemRequest, CartItemUpdateRequest, CartResponse
from app.cart.repository import CartRepository
from app.cart.service import CartService
from app.catalog.models import ProductRecommendationsResponse
from app.catalog.router import get_catalog_service
from app.catalog.service import CatalogService

router = APIRouter(prefix="/carts", tags=["carts"])


@lru_cache
def get_cart_repository() -> CartRepository:
    return CartRepository()


def get_cart_service(catalog_service: CatalogService = Depends(get_catalog_service)) -> CartService:
    return CartService(get_cart_repository(), catalog_service)


@router.post("", response_model=CartResponse, status_code=status.HTTP_201_CREATED)
def create_cart(service: CartService = Depends(get_cart_service)) -> CartResponse:
    return service.create_cart()


@router.get("/{cart_id}", response_model=CartResponse)
def get_cart(cart_id: str, service: CartService = Depends(get_cart_service)) -> CartResponse:
    return service.get_cart(cart_id)


@router.post("/{cart_id}/items", response_model=CartResponse)
def add_item(cart_id: str, request: CartItemRequest, service: CartService = Depends(get_cart_service)) -> CartResponse:
    return service.add_item(cart_id, request.product_id, request.quantity)


@router.patch("/{cart_id}/items/{product_id}", response_model=CartResponse)
def update_item(
    cart_id: str,
    product_id: str,
    request: CartItemUpdateRequest,
    service: CartService = Depends(get_cart_service),
) -> CartResponse:
    return service.update_item(cart_id, product_id, request.quantity)


@router.delete("/{cart_id}/items/{product_id}", response_model=CartResponse)
def remove_item(cart_id: str, product_id: str, service: CartService = Depends(get_cart_service)) -> CartResponse:
    return service.remove_item(cart_id, product_id)


@router.get("/{cart_id}/recommendations", response_model=ProductRecommendationsResponse)
def get_cart_recommendations(
    cart_id: str,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
    service: CartService = Depends(get_cart_service),
) -> ProductRecommendationsResponse:
    return service.recommend_for_cart(cart_id, limit=limit)
