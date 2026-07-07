from app.cart.models import Cart


class CartRepository:
    def __init__(self) -> None:
        self._carts: dict[str, Cart] = {}

    def create(self) -> Cart:
        cart = Cart()
        self._carts[cart.id] = cart
        return cart

    def get(self, cart_id: str) -> Cart | None:
        return self._carts.get(cart_id)

    def save(self, cart: Cart) -> Cart:
        self._carts[cart.id] = cart
        return cart
