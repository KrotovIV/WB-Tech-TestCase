import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import UserLogoutSerializer
from rest_framework_simplejwt.tokens import RefreshToken

# Создаем логгер для приложения users
logger = logging.getLogger('users')


class UserLogoutService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Starting logout process for user ID: {user.id if user else 'Unknown'}")
        logger.debug(f"Logout request data received")

        # валидация
        serializer = UserLogoutSerializer(data=data)
        if not serializer.is_valid():
            logger.warning(f"Logout validation failed: {serializer.errors}")
            return ServiceResult.failure(
                error=serializer.errors
            )

        logger.info("Logout data validation successful")
        refresh_token = serializer.validated_data['refresh']

        # Логируем только часть токена для безопасности
        token_preview = f"{refresh_token[:10]}..." if refresh_token else "None"
        logger.debug(f"Processing refresh token: {token_preview}")

        token = RefreshToken(refresh_token)
        token.blacklist()

        logger.info(
            f"Token successfully blacklisted for user ID: {user.id if user else 'Unknown'}")
        logger.debug(f"Token blacklisted: {token_preview}")

        logger.info(
            f"Logout completed successfully for user ID: {user.id if user else 'Unknown'}")
        return ServiceResult.success(
            {
                "message": "Successfully logged out",
            }
        )
