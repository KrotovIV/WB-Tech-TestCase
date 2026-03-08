from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken


class TestOrderListView:
    url = reverse('orders:list')

    def test_list_orders_authenticated(self, db, user_with_balance, order):
        """Тест получения заказов авторизованным пользователем"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_balance)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.get(self.url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
        assert 'orders' in response.data['data']
        assert response.data['data']['total_orders'] == 1

    def test_list_orders_unauthenticated(self, client):
        """Тест получения заказов неавторизованным пользователем"""
        response = client.get(self.url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
