from base.base_service import BaseService, ServiceResult
from ..serializers import UserLoginSerializer
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


class UserLoginService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # валидация
        serializer = UserLoginSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors
            )

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        # Проверяем учетные данные и статус пользователя
        auth_result = self.authenticate_user(username, password)

        if not auth_result['success']:
            return ServiceResult.failure(
                error=auth_result['error'],
                status_code=auth_result['status_code']
            )

        user = auth_result['user']
        refresh = RefreshToken.for_user(user)

        return ServiceResult.success(
            {
                "message": "login successful",
                "tokens": {
                    "access": str(refresh.access_token),
                    "refresh": str(refresh)
                }
            }
        )

    def authenticate_user(self, username, password):
        """
        Кастомная аутентификация с разделением ошибок:
        - Неверный логин/пароль -> 401
        - Неактивный пользователь -> 403
        """
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            return {
                'success': False,
                'error': 'Wrong username or password',
                'status_code': 401
            }

        # Проверяем активность пользователя
        if not user.is_active:
            return {
                'success': False,
                'error': 'User is deactivated',
                'status_code': 403
            }

        # Проверяем пароль
        if not user.check_password(password):
            return {
                'success': False,
                'error': 'Wrong username or password',
                'status_code': 401
            }

        return {
            'success': True,
            'user': user
        }
