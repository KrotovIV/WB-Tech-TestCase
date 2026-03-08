from base.base_service import BaseService, ServiceResult
from ..serializers import UpdateCartItemSerializer
from ..models import CartItem


class UpdateCartItemService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # Валидация
        serializer = UpdateCartItemSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors
            )

        # Получаем данные
        cart_item_id = serializer.validated_data['item_id']
        new_amount = serializer.validated_data['new_amount']

        # Проверяем, что позиция принадлежит корзине текущего пользователя
        try:
            cart_item = CartItem.objects.select_related('item').get(
                item=cart_item_id,
                cart=user.cart
            )
        except CartItem.DoesNotExist:
            return ServiceResult.failure(error="Cart item not found")

        # Обновляем количество
        cart_item.quantity = new_amount
        cart_item.save()

        return ServiceResult.success(
            data={
                "message": "Cart item updated successfully",
                "cart_item_id": cart_item_id,
                "item_id": cart_item.item.id,
                "new_amount": new_amount
            },
        )
