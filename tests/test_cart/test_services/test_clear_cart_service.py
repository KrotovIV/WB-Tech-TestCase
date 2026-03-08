from cart.services.clear_cart_service import ClearCartService
from cart.models import CartItem


class TestClearCartService:

    def test_clear_empty_cart(self, db, user_with_cart):
        """Тест очистки пустой корзины"""
        service = ClearCartService()
        result = service.execute(user=user_with_cart)

        assert result.success is True
        assert result.status_code == 200
        assert result.data['deleted_items_count'] == 0
        assert "Cart cleared successfully" in result.data['message']

    def test_clear_cart_with_items(self, db, user_with_cart, cart_with_item, product):
        """Тест очистки корзины с товарами"""
        # Проверяем что товар есть
        assert CartItem.objects.filter(cart=user_with_cart.cart).count() == 1

        service = ClearCartService()
        result = service.execute(user=user_with_cart)

        assert result.success is True
        assert result.data['deleted_items_count'] == 1

        # Проверяем что корзина пуста
        assert CartItem.objects.filter(cart=user_with_cart.cart).count() == 0

    def test_clear_cart_with_multiple_items(self, db, user_with_cart, product, another_product):
        """Тест очистки корзины с несколькими товарами"""
        # Добавляем два товара
        cart = user_with_cart.cart
        CartItem.objects.create(cart=cart, item=product, quantity=2)
        CartItem.objects.create(cart=cart, item=another_product, quantity=3)

        assert CartItem.objects.filter(cart=cart).count() == 2

        service = ClearCartService()
        result = service.execute(user=user_with_cart)

        assert result.success is True
        assert result.data['deleted_items_count'] == 2
        assert CartItem.objects.filter(cart=cart).count() == 0
