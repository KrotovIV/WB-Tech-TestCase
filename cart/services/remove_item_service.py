import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import RemoveItemSerializer
from ..models import CartItem, Item

logger = logging.getLogger(__name__)


class RemoveItemService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Attempting to remove item from cart for user: {user.id if user else 'Unknown'}")

        # Валидация входных данных
        serializer = RemoveItemSerializer(data=data)
        if not serializer.is_valid():
            logger.warning(
                f"Item removal failed validation for user {user.id if user else 'Unknown'}: {serializer.errors}")
            return ServiceResult.failure(
                error=serializer.errors
            )

        cart = user.cart
        item_id = serializer.validated_data['id']

        logger.debug(
            f"User {user.id} attempting to remove item {item_id} from cart")

        try:
            item = Item.objects.get(id=item_id)
        except Item.DoesNotExist:
            logger.error(
                f"Item not found with id: {item_id} for user {user.id}")
            return ServiceResult.failure(error="Item not found")

        # Проверка наличия товара в корзине
        cart_item = self.get_cart_item(cart, item)
        if not cart_item:
            logger.warning(
                f"Item '{item.name}' (ID: {item_id}) is not in cart for user {user.id}")
            return ServiceResult.failure(
                error=f"Item '{item.name}' is not in your cart.",
            )

        # Удаляем товар из корзины
        cart_item.delete()
        logger.info(
            f"Successfully removed item '{item.name}' (ID: {item_id}) from cart for user {user.id}")

        return ServiceResult.success(
            data={
                "message": "Item removed from cart successfully",
                "item_id": item_id
            },
        )

    def get_cart_item(self, cart, item):
        logger.debug(f"Checking if item {item.id} exists in cart {cart.id}")
        try:
            cart_item = CartItem.objects.get(cart=cart, item=item)
            logger.debug(
                f"Found cart item with ID: {cart_item.id} for item {item.id}")
            return cart_item
        except CartItem.DoesNotExist:
            logger.debug(f"Item {item.id} not found in cart {cart.id}")
            return None
