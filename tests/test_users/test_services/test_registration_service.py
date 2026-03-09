from django.contrib.auth import get_user_model
from users.services.registration_service import UserRegistrationService
from cart.models import Cart

User = get_user_model()


class TestUserRegistrationService:
    def test_successful_registration(self, db, registration_data):
        """Тест успешной регистрации пользователя"""
        service = UserRegistrationService()
        result = service.execute(data=registration_data)

        assert result.success is True
        assert result.status_code == 201
        assert result.data['message'] == "User created successfully"
        assert 'user_id' in result.data
        assert result.data['username'] == registration_data['username']

        # Проверяем, что пользователь создан в БД
        user = User.objects.get(id=result.data['user_id'])
        assert user.username == registration_data['username']
        assert user.email == registration_data['email']
        assert user.first_name == registration_data['first_name']
        assert user.last_name == registration_data['last_name']
        assert user.check_password(registration_data['password'])
        assert user.balance == 0  # баланс по умолчанию

        # Проверяем, что корзина создана
        assert Cart.objects.filter(user=user).exists()

    def test_registration_with_existing_username(self, user, registration_data):
        """Тест регистрации с существующим именем пользователя"""
        registration_data['username'] = user.username

        service = UserRegistrationService()
        result = service.execute(data=registration_data)

        assert result.success is False
        assert result.status_code == 400
        response = result.to_response()
        assert response['status'] == 'error'
        assert 'message' in response

        assert User.objects.filter(username=user.username).count() == 1

    def test_registration_with_existing_email(self, user, registration_data):
        """Тест регистрации с существующим email"""
        registration_data['email'] = user.email

        service = UserRegistrationService()
        result = service.execute(data=registration_data)

        assert result.success is False
        assert result.status_code == 400
        response = result.to_response()
        assert response['status'] == 'error'
        assert 'message' in response

    def test_registration_with_invalid_data(self, db):
        """Тест регистрации с невалидными данными"""
        invalid_data = {
            'username': 'u',
            'email': 'invalid-email',
            'password': 'short',
            'first_name': '',
            'last_name': ''
        }

        service = UserRegistrationService()
        result = service.execute(data=invalid_data)

        assert result.success is False
        assert result.status_code == 400
        response = result.to_response()
        assert response['status'] == 'error'
        assert 'message' in response
        assert User.objects.count() == 0

    def test_registration_missing_required_fields(self, db):
        """Тест регистрации с отсутствующими обязательными полями"""
        incomplete_data = {
            'username': 'testuser'
        }

        service = UserRegistrationService()
        result = service.execute(data=incomplete_data)

        assert result.success is False
        assert result.status_code == 400
        response = result.to_response()
        assert response['status'] == 'error'
        assert 'message' in response
