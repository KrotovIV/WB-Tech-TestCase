from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken
from items.models import Item
from django.contrib.auth import get_user_model

User = get_user_model()


class TestItemDeleteView:
    url = reverse('items:delete')

    def test_delete_item_as_admin(self, db, item):
        """Тест удаления товара админом"""
        # Создаем админа
        admin = User.objects.create_superuser(
            username='admin',
            password='admin123',
            email='admin@example.com'
        )

        client = APIClient()
        refresh = RefreshToken.for_user(admin)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        item_id = item.id
        response = client.post(self.url, {'id': item_id}, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'

        # Проверяем что товар удален
        assert Item.objects.filter(id=item_id).count() == 0

    def test_delete_item_as_regular_user(self, db, item):
        """Тест удаления товара обычным пользователем"""
        # Создаем обычного пользователя
        user = User.objects.create_user(
            username='user',
            password='user123',
            email='user@example.com'
        )

        client = APIClient()
        refresh = RefreshToken.for_user(user)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {'id': item.id}, format='json')

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_delete_nonexistent_item(self, db):
        """Тест удаления несуществующего товара"""
        # Создаем админа
        admin = User.objects.create_superuser(
            username='admin2',
            password='admin123',
            email='admin2@example.com'
        )

        client = APIClient()
        refresh = RefreshToken.for_user(admin)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {'id': 999}, format='json')

        assert response.status_code == status.HTTP_404_NOT_FOUND
        assert response.data['status'] == 'error'

    def test_delete_missing_id(self, db):
        """Тест удаления без указания id"""
        # Создаем админа
        admin = User.objects.create_superuser(
            username='admin3',
            password='admin123',
            email='admin3@example.com'
        )

        client = APIClient()
        refresh = RefreshToken.for_user(admin)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
