from cart.services.cart_list_service import CartListService


class TestCartListService:

    def test_list_empty_cart(self, db, user_with_cart):
        """Тест получения пустой корзины"""
        service = CartListService()
        result = service.execute(user=user_with_cart)

        assert result.success is True
        assert result.status_code == 200
        assert 'items' in result.data
        assert len(result.data['items']) == 0

    def test_list_cart_with_items(self, db, user_with_cart, cart_with_item, product):
        """Тест получения корзины с товарами"""
        service = CartListService()
        result = service.execute(user=user_with_cart)

        assert result.success is True
        assert len(result.data['items']) == 1

        item_data = result.data['items'][0]
        assert 'cart' in item_data
        assert 'item' in item_data
        assert item_data['item'] == product.id
        assert 'quantity' in item_data

    def test_list_cart_with_multiple_items(self, db, user_with_cart, product, another_product):
        """Тест получения корзины с несколькими товарами"""
        # Добавляем два товара
        cart = user_with_cart.cart
        from cart.models import CartItem
        CartItem.objects.create(cart=cart, item=product, quantity=2)
        CartItem.objects.create(cart=cart, item=another_product, quantity=3)

        service = CartListService()
        result = service.execute(user=user_with_cart)

        assert result.success is True
        assert len(result.data['items']) == 2
