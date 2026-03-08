from django.urls import reverse
from rest_framework import status
from django.contrib.auth import get_user_model
from cart.models import Cart

User = get_user_model()


class TestUserRegistrationView:
    url = reverse('users:register')

    def test_successful_registration(self, client, registration_data, db):
        """Тест успешной регистрации через API"""
        response = client.post(self.url, registration_data, format='json')

        if response.status_code != 201:
            print(f"Response status: {response.status_code}")
            print(f"Response data: {response.data}")

        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['status'] == 'success'
        assert response.data['data']['message'] == "User created successfully"
        assert response.data['data']['username'] == registration_data['username']

        # Проверяем создание пользователя в БД
        user = User.objects.get(username=registration_data['username'])
        assert user.email == registration_data['email']
        assert user.first_name == registration_data['first_name']
        assert user.last_name == registration_data['last_name']
        assert user.check_password(registration_data['password'])

        # Проверяем создание корзины
        assert Cart.objects.filter(user=user).exists()

    def test_registration_existing_username(self, client, user, registration_data, db):
        """Тест регистрации с существующим username"""
        registration_data['username'] = user.username

        response = client.post(self.url, registration_data, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
        assert 'message' in response.data

    def test_registration_invalid_email(self, client, registration_data, db):
        """Тест регистрации с невалидным email"""
        registration_data['email'] = 'invalid-email'

        response = client.post(self.url, registration_data, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
        assert 'message' in response.data

    def test_registration_short_password(self, client, registration_data, db):
        """Тест регистрации с коротким паролем"""
        registration_data['password'] = 'short'

        response = client.post(self.url, registration_data, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
        assert 'message' in response.data

    def test_registration_missing_fields(self, client, db):
        """Тест регистрации с отсутствующими полями"""
        response = client.post(self.url, {}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'
        assert 'message' in response.data
