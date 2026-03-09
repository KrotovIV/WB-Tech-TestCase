from decimal import Decimal
from orders.services.create_order_service import CreateOrderServcie
from orders.models import Order


class TestCreateOrderService:

    def test_successful_create_order(self, db, user_with_balance, cart_with_items, products):
        """Тест успешного создания заказа"""
        initial_balance = user_with_balance.balance

        service = CreateOrderServcie()
        result = service.execute(user=user_with_balance)

        assert result.success is True
        assert result.status_code == 200

        data = result.data
        assert 'order_id' in data
        assert data['total_amount'] == 400.0  # 2*100 + 1*200
        assert data['new_balance'] == float(initial_balance) - 400.0
        assert len(data['items']) == 2

        # Проверяем создание заказа в БД
        order = Order.objects.get(id=data['order_id'])
        assert order.user == user_with_balance
        assert order.order_items.count() == 2

        # Проверяем списание со склада
        products[0].refresh_from_db()
        products[1].refresh_from_db()
        assert products[0].stock_quantity == 8  # 10 - 2
        assert products[1].stock_quantity == 4  # 5 - 1

        # Проверяем списание баланса
        user_with_balance.refresh_from_db()
        assert user_with_balance.balance == Decimal('600.00')  # 1000 - 400

        # Проверяем очистку корзины
        assert user_with_balance.cart.items.count() == 0

    def test_create_order_empty_cart(self, db, user_with_balance):
        """Тест создания заказа с пустой корзиной"""
        service = CreateOrderServcie()
        result = service.execute(user=user_with_balance)

        assert result.success is False
        assert result.status_code == 400
        assert "Корзина пуста" in result.error

    def test_create_order_insufficient_balance(self, db, user_with_balance, products):
        """Тест создания заказа при недостаточном балансе"""
        # Устанавливаем маленький баланс
        user_with_balance.balance = Decimal('300.00')
        user_with_balance.save()

        # Добавляем товары в корзину
        cart = user_with_balance.cart
        from cart.models import CartItem
        CartItem.objects.create(
            cart=cart,
            item=products[0],
            quantity=2  # сумма 200
        )
        CartItem.objects.create(
            cart=cart,
            item=products[1],
            quantity=1  # сумма 200, итого 400 > 300
        )

        service = CreateOrderServcie()
        result = service.execute(user=user_with_balance)

        assert result.success is False
        assert result.status_code == 400
        assert "Недостаточно средств" in result.error

        # Проверяем что баланс не изменился
        user_with_balance.refresh_from_db()
        assert user_with_balance.balance == Decimal('300.00')

    def test_create_order_insufficient_stock(self, db, user_with_balance, products):
        """Тест создания заказа при недостаточном количестве на складе"""
        # Устанавливаем мало товара на складе
        products[0].stock_quantity = 1
        products[0].save()

        # Добавляем товары в корзину
        cart = user_with_balance.cart
        from cart.models import CartItem
        CartItem.objects.create(
            cart=cart,
            item=products[0],
            quantity=2  # запрашиваем 2, а есть только 1
        )
        CartItem.objects.create(
            cart=cart,
            item=products[1],
            quantity=1
        )

        service = CreateOrderServcie()
        result = service.execute(user=user_with_balance)

        assert result.success is False
        assert result.status_code == 400
        assert "доступен в количестве" in result.error

        # Проверяем что количество на складе не изменилось
        products[0].refresh_from_db()
        assert products[0].stock_quantity == 1
