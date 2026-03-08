from base.base_service import BaseService, ServiceResult
from ..serializers import AddItemSerializer

from ..models import CartItem, Item


class AddItemService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # валидация
        serializer = AddItemSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors
            )

        cart = user.cart

        item_id = serializer.validated_data['id']
        amount = serializer.validated_data['amount']

        try:
            item = Item.objects.get(id=item_id)
        except Item.DoesNotExist:
            return ServiceResult.failure(error="Item not found")

        # проверка на наличие в корзине
        if self.item_already_exists(cart, item):
            return ServiceResult.failure(
                error=f"Item '{item.name}' is already in your cart. Please update quantity instead.",
            )

        CartItem.objects.create(
            cart=cart,
            item=item,
            quantity=amount
        )

        return ServiceResult.success(
            data={
                "message": "item added to cart successfully",
            },
        )

    def item_already_exists(self, cart, item):
        return CartItem.objects.filter(
            cart=cart,
            item=item
        ).first()
