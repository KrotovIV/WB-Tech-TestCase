from orders.services.order_list_service import OrderListService
from decimal import Decimal
from orders.models import Order, OrderItem
from users.models import User


class TestOrderListService:

    def test_list_orders_empty(self, db, user_with_balance):
        """Тест получения пустого списка заказов"""
        service = OrderListService()
        result = service.execute(user=user_with_balance)

        assert result.success is True
        assert result.status_code == 200
        assert 'orders' in result.data
        assert result.data['total_orders'] == 0
        assert len(result.data['orders']) == 0

    def test_list_orders_with_items(self, db, user_with_balance, order):
        """Тест получения списка заказов с товарами"""
        service = OrderListService()
        result = service.execute(user=user_with_balance)

        assert result.success is True
        assert result.data['total_orders'] == 1

        orders = result.data['orders']
        assert len(orders) == 1

        order_data = orders[0]
        assert 'id' in order_data
        assert 'created_at' in order_data
        assert 'order_items' in order_data
        assert len(order_data['order_items']) == 2
        assert order_data['items_count'] == 3  # 2 + 1
        assert order_data['total_price'] == 400  # 200 + 200

    def test_list_orders_multiple_orders(self, db, user_with_balance, products):
        """Тест получения нескольких заказов"""
        # Создаем два заказа
        order1 = Order.objects.create(user=user_with_balance)
        OrderItem.objects.create(
            order=order1,
            item=products[0],
            quantity=1,
            full_price=100
        )

        order2 = Order.objects.create(user=user_with_balance)
        OrderItem.objects.create(
            order=order2,
            item=products[1],
            quantity=2,
            full_price=400
        )

        service = OrderListService()
        result = service.execute(user=user_with_balance)

        assert result.success is True
        assert result.data['total_orders'] == 2
        assert len(result.data['orders']) == 2

        # Проверяем сортировку - сначала новые
        assert result.data['orders'][0]['id'] == order2.id
        assert result.data['orders'][1]['id'] == order1.id

    def test_list_orders_other_user_not_visible(self, db, user_with_balance, order):
        """Тест что пользователь видит только свои заказы"""
        # Создаем другого пользователя
        other_user = User.objects.create_user(
            username='otheruser',
            password='testpass123',
            email='other@example.com',
            balance=Decimal('500.00')
        )

        service = OrderListService()
        result = service.execute(user=other_user)

        assert result.success is True
        assert result.data['total_orders'] == 0
