from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken
from cart.models import CartItem


class TestRemoveItemView:
    url = reverse('cart:remove')

    def test_remove_item_authenticated(self, db, user_with_cart, cart_with_item, product):
        """Тест удаления товара из корзины"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_cart)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        data = {'id': product.id}

        response = client.post(self.url, data, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'

        # Проверяем что товар удален
        assert CartItem.objects.filter(
            cart=user_with_cart.cart,
            item=product
        ).count() == 0

    def test_remove_item_unauthenticated(self, client, product):
        """Тест удаления неавторизованным пользователем"""
        data = {'id': product.id}

        response = client.post(self.url, data, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_remove_nonexistent_item(self, db, user_with_cart):
        """Тест удаления несуществующего товара"""
        client = APIClient()
        refresh = RefreshToken.for_user(user_with_cart)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        data = {'id': 999}

        response = client.post(self.url, data, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
