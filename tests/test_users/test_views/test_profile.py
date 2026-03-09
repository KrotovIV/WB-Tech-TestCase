from django.urls import reverse
from rest_framework import status


class TestUserProfileView:
    url = reverse('users:profile')

    def test_get_profile_authenticated(self, auth_client, user):
        """Тест получения профиля авторизованным пользователем"""
        response = auth_client.get(self.url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
        assert response.data['data']['id'] == user.id
        assert response.data['data']['username'] == user.username
        assert response.data['data']['email'] == user.email
        assert response.data['data']['first_name'] == user.first_name
        assert response.data['data']['last_name'] == user.last_name
        assert response.data['data']['balance'] == str(user.balance)

    def test_get_profile_unauthenticated(self, client):
        """Тест получения профиля неавторизованным пользователем"""
        response = client.get(self.url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_profile_with_different_user(self, auth_client, another_user):
        """Тест что пользователь видит только свой профиль"""
        response = auth_client.get(self.url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['data']['id'] != another_user.id
        assert response.data['data']['username'] != another_user.username
