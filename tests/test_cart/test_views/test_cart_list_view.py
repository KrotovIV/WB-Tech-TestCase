from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken


class TestCartListView:
    url = reverse('cart:list')

    def test_list_cart_authenticated(self, db, user_with_cart, cart_with_item):
        """Тест получения корзины авторизованным пользователем"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_cart)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.get(self.url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
        assert 'items' in response.data['data']

    def test_list_cart_unauthenticated(self, client):
        """Тест получения корзины неавторизованным пользователем"""
        response = client.get(self.url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
