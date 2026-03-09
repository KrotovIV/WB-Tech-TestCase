from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken
from cart.models import CartItem


class TestUpdateCartItemView:
    url = reverse('cart:update')

    def test_update_item_authenticated(self, db, user_with_cart, cart_with_item, product):
        """Тест обновления количества товара"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_cart)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        data = {
            'item_id': product.id,
            'new_amount': 5
        }

        response = client.post(self.url, data, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'

        # Проверяем обновление
        cart_item = CartItem.objects.get(
            cart=user_with_cart.cart, item=product)
        assert cart_item.quantity == 5

    def test_update_item_unauthenticated(self, client, product):
        """Тест обновления неавторизованным пользователем"""
        data = {
            'item_id': product.id,
            'new_amount': 5
        }

        response = client.post(self.url, data, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_update_nonexistent_item(self, db, user_with_cart):
        """Тест обновления товара, которого нет в корзине"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_cart)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        data = {
            'item_id': 999,
            'new_amount': 5
        }

        response = client.post(self.url, data, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
