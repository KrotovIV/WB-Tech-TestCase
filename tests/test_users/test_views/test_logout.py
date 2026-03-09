from django.urls import reverse
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.test import APIClient


class TestUserLogoutView:
    url = reverse('users:logout')

    def test_successful_logout(self, user):
        """Тест успешного выхода из системы"""
        client = APIClient()
        refresh = RefreshToken.for_user(user)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(
            self.url, {'refresh': str(refresh)}, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
        assert response.data['data']['message'] == "Successfully logged out"

    def test_logout_unauthenticated(self, client):
        """Тест выхода неавторизованного пользователя"""
        response = client.post(
            self.url, {'refresh': 'some.token'}, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_logout_with_invalid_token(self, user):
        """Тест выхода с невалидным токеном"""
        client = APIClient()
        refresh = RefreshToken.for_user(user)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(
            self.url, {'refresh': 'invalid.token.string'}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
        assert 'message' in response.data

    def test_logout_without_token(self, user):
        """Тест выхода без предоставления токена"""
        client = APIClient()
        refresh = RefreshToken.for_user(user)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_logout_twice_with_same_token(self, user):
        """Тест повторного выхода с тем же токеном"""
        client = APIClient()
        refresh = RefreshToken.for_user(user)
        client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')

        # Первый выход
        response1 = client.post(
            self.url, {'refresh': str(refresh)}, format='json')
        assert response1.status_code == status.HTTP_200_OK

        # Второй выход с тем же токеном
        response2 = client.post(
            self.url, {'refresh': str(refresh)}, format='json')
        assert response2.status_code == status.HTTP_400_BAD_REQUEST
