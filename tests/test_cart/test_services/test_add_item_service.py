from cart.services.add_item_service import AddItemService
from cart.models import CartItem


class TestAddItemService:

    def test_successful_add_item(self, db, user_with_cart, product):
        """Тест успешного добавления товара в корзину"""
        # Используем реальный ID товара
        data = {
            'id': product.id,
            'amount': 2
        }

        service = AddItemService()
        result = service.execute(user=user_with_cart, data=data)

        assert result.success is True
        assert result.status_code == 200
        assert result.data['message'] == "item added to cart successfully"

        # Проверяем что товар добавлен в корзину
        cart_item = CartItem.objects.get(
            cart=user_with_cart.cart, item=product)
        assert cart_item.quantity == 2

    def test_add_nonexistent_item(self, db, user_with_cart):
        """Тест добавления несуществующего товара"""
        data = {
            'id': 999,
            'amount': 2
        }

        service = AddItemService()
        result = service.execute(user=user_with_cart, data=data)

        assert result.success is False
        assert result.status_code == 400
        assert result.error == "Item not found"

    def test_add_duplicate_item(self, db, user_with_cart, product, cart_with_item):
        """Тест добавления товара, который уже есть в корзине"""
        data = {
            'id': product.id,
            'amount': 2
        }

        service = AddItemService()
        result = service.execute(user=user_with_cart, data=data)

        assert result.success is False
        assert result.status_code == 400
        assert "already in your cart" in result.error

    def test_add_item_invalid_data(self, db, user_with_cart):
        """Тест добавления с невалидными данными"""
        service = AddItemService()
        result = service.execute(user=user_with_cart, data={})

        assert result.success is False
        assert result.status_code == 400
