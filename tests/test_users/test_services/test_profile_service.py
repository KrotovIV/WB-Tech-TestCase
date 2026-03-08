from decimal import Decimal
from users.services.profile_service import UserProfileService


class TestUserProfileService:
    def test_get_profile_success(self, user):
        """Тест успешного получения профиля"""
        service = UserProfileService()
        result = service.execute(user=user)

        assert result.success is True
        assert result.status_code == 200
        assert result.data['id'] == user.id
        assert result.data['username'] == user.username
        assert result.data['email'] == user.email
        assert result.data['first_name'] == user.first_name
        assert result.data['last_name'] == user.last_name
        assert result.data['balance'] == str(user.balance)

    def test_get_profile_without_user(self, db):
        """Тест получения профиля без пользователя"""
        service = UserProfileService()
        result = service.execute(user=None)

        assert result.success is False
        response = result.to_response()
        assert response['status'] == 'error'
        assert 'message' in response

    def test_profile_balance_format(self, user):
        """Тест формата баланса в профиле"""
        user.balance = Decimal('1234.56')
        user.save()

        service = UserProfileService()
        result = service.execute(user=user)

        assert result.success is True
        assert result.data['balance'] == '1234.56'

    def test_profile_with_updated_data(self, user):
        """Тест профиля после обновления данных пользователя"""
        user.first_name = 'Updated'
        user.last_name = 'Name'
        user.email = 'updated@example.com'
        user.save()

        service = UserProfileService()
        result = service.execute(user=user)

        assert result.success is True
        assert result.data['first_name'] == 'Updated'
        assert result.data['last_name'] == 'Name'
        assert result.data['email'] == 'updated@example.com'
