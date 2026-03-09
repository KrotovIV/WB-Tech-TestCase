import logging
from base.base_service import BaseService, ServiceResult
from cart.models import Cart, CartItem

logger = logging.getLogger(__name__)


class ClearCartService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Attempting to clear cart for user: {user.id if user else 'Unknown'}")

        # Получаем корзину пользователя
        cart = Cart.objects.get(user=user)
        logger.debug(f"Found cart with ID: {cart.id} for user {user.id}")

        # Получаем количество элементов до удаления
        items_before = CartItem.objects.filter(cart=cart).count()
        logger.debug(f"Cart contains {items_before} items before clearing")

        # Удаляем все элементы корзины
        deleted_count, _ = CartItem.objects.filter(cart=cart).delete()

        logger.info(
            f"Successfully cleared cart for user {user.id}. Deleted {deleted_count} items")

        return ServiceResult.success(
            data={
                "message": f"Cart cleared successfully. Deleted {deleted_count} items.",
                "deleted_items_count": deleted_count
            }
        )
