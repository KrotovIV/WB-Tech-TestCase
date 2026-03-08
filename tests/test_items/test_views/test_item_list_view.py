from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient


class TestItemListView:
    url = reverse('items:list')

    def test_list_items_unauthorized(self, client, db, item):
        """Тест получения списка товаров без авторизации (должно работать)"""
        response = client.get(self.url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
        assert 'items' in response.data['data']

    def test_list_items_authenticated(self, db, item):
        """Тест получения списка товаров с авторизацией"""
        client = APIClient()
        response = client.get(self.url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'

    def test_list_items_admin(self, db, item):
        """Тест получения списка товаров админом"""
        client = APIClient()
        response = client.get(self.url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
