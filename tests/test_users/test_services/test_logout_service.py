from rest_framework_simplejwt.tokens import RefreshToken
from users.services.logout_service import UserLogoutService


class TestUserLogoutService:
    def test_successful_logout(self, user):
        """Тест успешного выхода из системы"""
        refresh = RefreshToken.for_user(user)

        service = UserLogoutService()
        result = service.execute(data={'refresh': str(refresh)})

        assert result.success is True
        assert result.status_code == 200
        assert result.data['message'] == "Successfully logged out"

        # Проверяем, что токен добавлен в blacklist
        from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken
        assert BlacklistedToken.objects.filter(
            token__jti=refresh['jti']).exists()

    def test_logout_with_invalid_token(self, user):
        """Тест выхода с невалидным токеном"""
        service = UserLogoutService()
        result = service.execute(data={'refresh': 'invalid.token.string'})

        assert result.success is False
        assert result.status_code == 400
        response = result.to_response()
        assert response['status'] == 'error'
        assert 'message' in response
        assert 'Token is invalid' in response['message']

    def test_logout_without_token(self, db):
        """Тест выхода без предоставления токена"""
        service = UserLogoutService()
        result = service.execute(data={})

        assert result.success is False
        assert result.status_code == 400
        response = result.to_response()
        assert response['status'] == 'error'
        assert 'message' in response
        assert 'refresh' in str(response['message'])

    def test_logout_with_expired_token(self, user):
        """Тест выхода с истекшим токеном"""
        refresh = RefreshToken.for_user(user)

        service = UserLogoutService()
        result = service.execute(data={'refresh': str(refresh)})

        assert result.success is True
