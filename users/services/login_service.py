import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import UserLoginSerializer
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()

# Создаем логгер для приложения users
logger = logging.getLogger('users')


class UserLoginService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info("Starting user login process")
        logger.debug(
            f"Login request data received for username: {data.get('username') if data else 'Unknown'}")

        # валидация
        serializer = UserLoginSerializer(data=data)
        if not serializer.is_valid():
            logger.warning(f"Login validation failed: {serializer.errors}")
            return ServiceResult.failure(
                error=serializer.errors
            )

        logger.info("Login data validation successful")
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        # Проверяем учетные данные и статус пользователя
        logger.debug(f"Authenticating user: {username}")
        auth_result = self.authenticate_user(username, password)

        if not auth_result['success']:
            logger.warning(
                f"Authentication failed for user {username}: {auth_result['error']} (status: {auth_result['status_code']})")
            return ServiceResult.failure(
                error=auth_result['error'],
                status_code=auth_result['status_code']
            )

        user = auth_result['user']
        logger.info(
            f"User {username} (ID: {user.id}) authenticated successfully")

        logger.debug(f"Generating JWT tokens for user ID: {user.id}")
        refresh = RefreshToken.for_user(user)

        logger.info(
            f"Login completed successfully for user: {username} (ID: {user.id})")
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
        logger.debug(f"Authenticate_user called for username: {username}")

        try:
            user = User.objects.get(username=username)
            logger.debug(f"User found in database: {username}")
        except User.DoesNotExist:
            logger.warning(f"User not found in database: {username}")
            return {
                'success': False,
                'error': 'Wrong username or password',
                'status_code': 401
            }

        # Проверяем активность пользователя
        if not user.is_active:
            logger.warning(
                f"Deactivated user attempted login: {username} (ID: {user.id})")
            return {
                'success': False,
                'error': 'User is deactivated',
                'status_code': 403
            }

        # Проверяем пароль
        if not user.check_password(password):
            logger.warning(
                f"Invalid password attempt for user: {username} (ID: {user.id})")
            return {
                'success': False,
                'error': 'Wrong username or password',
                'status_code': 401
            }

        logger.debug(
            f"User {username} (ID: {user.id}) successfully authenticated in authenticate_user")
        return {
            'success': True,
            'user': user
        }
