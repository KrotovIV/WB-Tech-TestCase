from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken
from orders.models import Order


class TestCreateOrderView:
    url = reverse('orders:create')

    def test_create_order_authenticated(self, db, user_with_balance, cart_with_items):
        """Тест создания заказа авторизованным пользователем"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_balance)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'

        data = response.data['data']
        assert 'order_id' in data
        assert 'total_amount' in data
        assert 'new_balance' in data
        assert 'items' in data
        assert len(data['items']) == 2

        # Проверяем что заказ создан
        assert Order.objects.filter(id=data['order_id']).exists()

    def test_create_order_unauthenticated(self, client):
        """Тест создания заказа неавторизованным пользователем"""
        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_create_order_empty_cart(self, db, user_with_balance):
        """Тест создания заказа с пустой корзиной"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_balance)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
        assert "Корзина пуста" in response.data['message']

    def test_create_order_insufficient_balance(self, db, user_with_balance, products):
        """Тест создания заказа при недостаточном балансе"""
        # Устанавливаем маленький баланс
        user_with_balance.balance = 300.00
        user_with_balance.save()

        # Добавляем товары в корзину
        from cart.models import CartItem
        cart = user_with_balance.cart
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

        client = APIClient()
        refresh = RefreshToken.for_user(user_with_balance)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert "Недостаточно средств" in response.data['message']
