from base.base_service import BaseService, ServiceResult
from ..serializers import RemoveItemSerializer
from ..models import CartItem, Item


class RemoveItemService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # Валидация входных данных
        serializer = RemoveItemSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors
            )

        cart = user.cart
        item_id = serializer.validated_data['id']

        try:
            item = Item.objects.get(id=item_id)
        except Item.DoesNotExist:
            return ServiceResult.failure(error="Item not found")

        # Проверка наличия товара в корзине
        cart_item = self.get_cart_item(cart, item)
        if not cart_item:
            return ServiceResult.failure(
                error=f"Item '{item.name}' is not in your cart.",
            )

        # Удаляем товар из корзины
        cart_item.delete()

        return ServiceResult.success(
            data={
                "message": "Item removed from cart successfully",
                "item_id": item_id
            },
        )

    def get_cart_item(self, cart, item):
        try:
            return CartItem.objects.get(cart=cart, item=item)
        except CartItem.DoesNotExist:
            return None
