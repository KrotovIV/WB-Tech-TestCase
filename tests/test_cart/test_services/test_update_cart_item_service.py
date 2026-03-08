from cart.services.update_cart_item_service import UpdateCartItemService
from cart.models import CartItem


class TestUpdateCartItemService:

    def test_successful_update(self, db, user_with_cart, cart_with_item, product, update_data):
        """Тест успешного обновления количества товара"""
        service = UpdateCartItemService()
        result = service.execute(user=user_with_cart, data=update_data)

        assert result.success is True
        assert result.status_code == 200
        assert result.data['message'] == "Cart item updated successfully"
        assert result.data['new_amount'] == update_data['new_amount']

        # Проверяем обновление в БД
        cart_item = CartItem.objects.get(
            cart=user_with_cart.cart, item=product)
        assert cart_item.quantity == update_data['new_amount']

    def test_update_nonexistent_item(self, db, user_with_cart):
        """Тест обновления товара, которого нет в корзине"""
        data = {
            'item_id': 999,
            'new_amount': 5
        }

        service = UpdateCartItemService()
        result = service.execute(user=user_with_cart, data=data)

        assert result.success is False
        assert result.status_code == 400
        assert result.error == "Cart item not found"

    def test_update_invalid_amount(self, db, user_with_cart, product):
        """Тест обновления с невалидным количеством"""
        data = {
            'item_id': product.id,
            'new_amount': 0  # меньше минимального
        }

        service = UpdateCartItemService()
        result = service.execute(user=user_with_cart, data=data)

        assert result.success is False
        assert result.status_code == 400

    def test_update_missing_fields(self, db, user_with_cart):
        """Тест обновления с отсутствующими полями"""
        service = UpdateCartItemService()
        result = service.execute(user=user_with_cart, data={})

        assert result.success is False
        assert result.status_code == 400
