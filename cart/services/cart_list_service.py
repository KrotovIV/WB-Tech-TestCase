from base.base_service import BaseService, ServiceResult
from ..models import Cart, CartItem
from ..serializers import CartItemsListSerializer


class CartListService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # Получаем корзину пользователя
        cart = Cart.objects.get(user=user)

        # Получаем все элементы корзины с связанными товарами
        cart_items = CartItem.objects.filter(
            cart=cart).select_related('item')

        serializer = CartItemsListSerializer(cart_items, many=True)

        # заглушка
        return ServiceResult.success(
            data={
                "items": serializer.data,
            },
        )
