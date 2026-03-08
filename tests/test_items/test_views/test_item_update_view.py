from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model

User = get_user_model()


class TestItemUpdateView:
    url = reverse('items:update')

    def test_update_item_as_admin(self, db, item):
        """Тест обновления товара админом"""
        # Создаем админа
        admin = User.objects.create_superuser(
            username='admin',
            password='admin123',
            email='admin@example.com'
        )

        client = APIClient()
        refresh = RefreshToken.for_user(admin)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        update_data = {
            'id': item.id,
            'name': 'Обновленный админом',
            'description': 'Новое описание',
            'price': '1999.99',
            'stock_quantity': 15
        }

        response = client.post(self.url, update_data, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'

        # Проверяем обновление
        item.refresh_from_db()
        assert item.name == update_data['name']

    def test_update_item_as_regular_user(self, db, item):
        """Тест обновления товара обычным пользователем"""
        # Создаем обычного пользователя
        user = User.objects.create_user(
            username='user',
            password='user123',
            email='user@example.com'
        )

        client = APIClient()
        refresh = RefreshToken.for_user(user)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        update_data = {
            'id': item.id,
            'name': 'Обновленный пользователем',
            'description': 'Новое описание',
            'price': '1999.99',
            'stock_quantity': 15
        }

        response = client.post(self.url, update_data, format='json')

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_update_nonexistent_item(self, db):
        """Тест обновления несуществующего товара"""
        # Создаем админа
        admin = User.objects.create_superuser(
            username='admin2',
            password='admin123',
            email='admin2@example.com'
        )

        client = APIClient()
        refresh = RefreshToken.for_user(admin)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        update_data = {
            'id': 999,
            'name': 'Обновленный товар',
            'description': 'Новое описание',
            'price': '1999.99',
            'stock_quantity': 15
        }

        response = client.post(self.url, update_data, format='json')

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.data['status'] == 'error'
