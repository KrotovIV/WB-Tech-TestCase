import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import UpdateCartItemSerializer
from ..models import CartItem

logger = logging.getLogger(__name__)


class UpdateCartItemService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Attempting to update cart item for user: {user.id if user else 'Unknown'}")

        # Валидация
        serializer = UpdateCartItemSerializer(data=data)
        if not serializer.is_valid():
            logger.warning(
                f"Cart item update failed validation for user {user.id if user else 'Unknown'}: {serializer.errors}")
            return ServiceResult.failure(
                error=serializer.errors
            )

        # Получаем данные
        cart_item_id = serializer.validated_data['item_id']
        new_amount = serializer.validated_data['new_amount']

        logger.debug(
            f"User {user.id} attempting to update cart item {cart_item_id} to amount {new_amount}")

        # Проверяем, что позиция принадлежит корзине текущего пользователя
        try:
            cart_item = CartItem.objects.select_related('item').get(
                item=cart_item_id,
                cart=user.cart
            )
            logger.debug(
                f"Found cart item with ID: {cart_item.id} for user {user.id}")
        except CartItem.DoesNotExist:
            logger.warning(
                f"Cart item {cart_item_id} not found for user {user.id}")
            return ServiceResult.failure(error="Cart item not found")

        old_amount = cart_item.quantity
        cart_item.quantity = new_amount
        cart_item.save()

        logger.info(
            f"Successfully updated cart item {cart_item_id} for user {user.id}: amount changed from {old_amount} to {new_amount}")

        return ServiceResult.success(
            data={
                "message": "Cart item updated successfully",
                "cart_item_id": cart_item_id,
                "item_id": cart_item.item.id,
                "new_amount": new_amount
            },
        )
