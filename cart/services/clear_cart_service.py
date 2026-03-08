from base.base_service import BaseService, ServiceResult
from cart.models import Cart, CartItem


class ClearCartService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:

        # Получаем корзину пользователя
        cart = Cart.objects.get(user=user)

        # Удаляем все элементы корзины
        deleted_count, _ = CartItem.objects.filter(cart=cart).delete()

        return ServiceResult.success(
            data={
                "message": f"Cart cleared successfully. Deleted {deleted_count} items.",
                "deleted_items_count": deleted_count
            }
        )
