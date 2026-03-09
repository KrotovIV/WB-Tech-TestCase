import logging
from base.base_service import BaseService, ServiceResult
from ..models import Cart, CartItem
from ..serializers import CartItemsListSerializer

logger = logging.getLogger(__name__)


class CartListService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Fetching cart items for user: {user.id if user else 'Unknown'}")

        # Получаем корзину пользователя
        cart = Cart.objects.get(user=user)
        logger.debug(f"Found cart with ID: {cart.id} for user {user.id}")

        # Получаем все элементы корзины с связанными товарами
        cart_items = CartItem.objects.filter(
            cart=cart).select_related('item')

        item_count = cart_items.count()
        logger.info(f"Found {item_count} items in cart for user {user.id}")

        serializer = CartItemsListSerializer(cart_items, many=True)

        logger.debug(f"Serialized {item_count} cart items for user {user.id}")

        return ServiceResult.success(
            data={
                "items": serializer.data,
            },
        )
