from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken
from cart.models import CartItem


class TestClearCartView:
    url = reverse('cart:clear')

    def test_clear_cart_authenticated(self, db, user_with_cart, cart_with_item):
        """Тест очистки корзины авторизованным пользователем"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_cart)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
        assert response.data['data']['deleted_items_count'] == 1

        # Проверяем что корзина пуста
        assert CartItem.objects.filter(cart=user_with_cart.cart).count() == 0

    def test_clear_cart_unauthenticated(self, client):
        """Тест очистки корзины неавторизованным пользователем"""
        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_clear_empty_cart(self, db, user_with_cart):
        """Тест очистки пустой корзины"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_cart)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['data']['deleted_items_count'] == 0
