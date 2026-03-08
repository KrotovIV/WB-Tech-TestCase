from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken
from items.models import Item
from django.contrib.auth import get_user_model

User = get_user_model()


class TestItemCreateView:
    url = reverse('items:create')

    def test_create_item_as_admin(self, db, item_data):
        """Тест создания товара админом"""
        # Создаем админа и клиент для него
        admin = User.objects.create_superuser(
            username='admin',
            password='admin123',
            email='admin@example.com'
        )

        client = APIClient()
        refresh = RefreshToken.for_user(admin)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, item_data, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
        assert 'id' in response.data['data']

        # Проверяем что товар создан
        assert Item.objects.filter(id=response.data['data']['id']).exists()

    def test_create_item_as_regular_user(self, db, item_data):
        """Тест создания товара обычным пользователем (должно быть запрещено)"""
        # Создаем обычного пользователя
        user = User.objects.create_user(
            username='user',
            password='user123',
            email='user@example.com'
        )

        client = APIClient()
        refresh = RefreshToken.for_user(user)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, item_data, format='json')

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_create_item_unauthorized(self, client, item_data):
        """Тест создания товара без авторизации"""
        response = client.post(self.url, item_data, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_create_item_invalid_data(self, db):
        """Тест создания товара с невалидными данными"""
        # Создаем админа
        admin = User.objects.create_superuser(
            username='admin2',
            password='admin123',
            email='admin2@example.com'
        )

        client = APIClient()
        refresh = RefreshToken.for_user(admin)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
