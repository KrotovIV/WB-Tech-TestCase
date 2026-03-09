from users.services.login_service import UserLoginService
from django.contrib.auth import get_user_model

User = get_user_model()


class TestUserLoginService:
    def test_successful_login(self, user, login_data):
        """Тест успешной авторизации"""
        service = UserLoginService()
        result = service.execute(data=login_data)

        assert result.success is True
        assert result.status_code == 200
        assert result.data['message'] == "login successful"
        assert 'tokens' in result.data
        assert 'access' in result.data['tokens']
        assert 'refresh' in result.data['tokens']

    def test_login_wrong_password(self, user, login_data):
        """Тест авторизации с неверным паролем"""
        login_data['password'] = 'wrongpassword'

        service = UserLoginService()
        result = service.execute(data=login_data)

        assert result.success is False
        assert result.status_code == 401
        assert result.error == 'Wrong username or password'

    def test_login_wrong_username(self, user, login_data):
        """Тест авторизации с неверным именем пользователя"""
        login_data['username'] = 'nonexistent'

        service = UserLoginService()
        result = service.execute(data=login_data)

        assert result.success is False
        assert result.status_code == 401
        assert result.error == 'Wrong username or password'

    def test_login_inactive_user(self, user, login_data):
        """Тест авторизации неактивного пользователя"""
        user.is_active = False
        user.save()

        service = UserLoginService()
        result = service.execute(data=login_data)

        assert result.success is False
        assert result.status_code == 403
        assert result.error == 'User is deactivated'

    def test_login_missing_fields(self, db):
        """Тест авторизации с отсутствующими полями"""
        incomplete_data = {
            'username': 'testuser'
            # password отсутствует
        }

        service = UserLoginService()
        result = service.execute(data=incomplete_data)

        assert result.success is False
        assert result.status_code == 400
        assert 'message' in result.to_response()
        assert 'password' in str(result.error)

    def test_login_empty_data(self, db):
        """Тест авторизации с пустыми данными"""
        service = UserLoginService()
        result = service.execute(data={})

        assert result.success is False
        assert result.status_code == 400
        assert result.error is not None
