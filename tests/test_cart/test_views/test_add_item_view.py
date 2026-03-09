from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken
from cart.models import CartItem


class TestAddItemView:
    url = reverse('cart:add')

    def test_add_item_authenticated(self, db, user_with_cart, product):
        """Тест добавления товара авторизованным пользователем"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_cart)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        data = {
            'id': product.id,
            'amount': 2
        }

        response = client.post(self.url, data, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
        assert response.data['data']['message'] == "item added to cart successfully"

        # Проверяем что товар добавлен
        assert CartItem.objects.filter(
            cart=user_with_cart.cart,
            item=product
        ).exists()

    def test_add_item_unauthenticated(self, client, product):
        """Тест добавления товара неавторизованным пользователем"""
        data = {
            'id': product.id,
            'amount': 2
        }

        response = client.post(self.url, data, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_add_item_invalid_data(self, db, user_with_cart):
        """Тест добавления с невалидными данными"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_cart)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
