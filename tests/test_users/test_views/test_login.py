from django.urls import reverse
from rest_framework import status


class TestUserLoginView:
    url = reverse('users:login')

    def test_successful_login(self, client, user, login_data):
        """Тест успешной авторизации через API"""
        response = client.post(self.url, login_data, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
        assert response.data['data']['message'] == "login successful"
        assert 'tokens' in response.data['data']
        assert 'access' in response.data['data']['tokens']
        assert 'refresh' in response.data['data']['tokens']

    def test_login_wrong_password(self, client, user, login_data):
        """Тест авторизации с неверным паролем"""
        login_data['password'] = 'wrongpassword'

        response = client.post(self.url, login_data, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert response.data['status'] == 'error'
        assert response.data['message'] == 'Wrong username or password'

    def test_login_wrong_username(self, client, user, login_data):
        """Тест авторизации с неверным username"""
        login_data['username'] = 'nonexistent'

        response = client.post(self.url, login_data, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED
        assert response.data['status'] == 'error'
        assert 'message' in response.data

    def test_login_inactive_user(self, client, user, login_data):
        """Тест авторизации неактивного пользователя"""
        user.is_active = False
        user.save()

        response = client.post(self.url, login_data, format='json')

        assert response.status_code == status.HTTP_403_FORBIDDEN
        assert response.data['message'] == 'User is deactivated'

    def test_login_missing_fields(self, client):
        """Тест авторизации с отсутствующими полями"""
        response = client.post(self.url, {'username': 'test'}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_login_empty_data(self, client):
        """Тест авторизации с пустыми данными"""
        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
