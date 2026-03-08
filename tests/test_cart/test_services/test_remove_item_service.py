from cart.services.remove_item_service import RemoveItemService
from cart.models import CartItem


class TestRemoveItemService:

    def test_successful_remove(self, db, user_with_cart, cart_with_item, product, remove_data):
        """Тест успешного удаления товара из корзины"""
        service = RemoveItemService()
        result = service.execute(user=user_with_cart, data=remove_data)

        assert result.success is True
        assert result.status_code == 200
        assert result.data['message'] == "Item removed from cart successfully"
        assert result.data['item_id'] == product.id

        # Проверяем что товар удален
        assert CartItem.objects.filter(
            cart=user_with_cart.cart, item=product).count() == 0

    def test_remove_nonexistent_item(self, db, user_with_cart):
        """Тест удаления несуществующего товара"""
        data = {'id': 999}

        service = RemoveItemService()
        result = service.execute(user=user_with_cart, data=data)

        assert result.success is False
        assert result.status_code == 400
        assert result.error == "Item not found"

    def test_remove_item_not_in_cart(self, db, user_with_cart, another_product):
        """Тест удаления товара, которого нет в корзине"""
        data = {'id': another_product.id}

        service = RemoveItemService()
        result = service.execute(user=user_with_cart, data=data)

        assert result.success is False
        assert result.status_code == 400
        assert "not in your cart" in result.error

    def test_remove_missing_id(self, db, user_with_cart):
        """Тест удаления без указания id"""
        service = RemoveItemService()
        result = service.execute(user=user_with_cart, data={})

        assert result.success is False
        assert result.status_code == 400
