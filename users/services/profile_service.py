import logging
from base.base_service import BaseService, ServiceResult

# Создаем логгер для приложения users
logger = logging.getLogger('users')


class UserProfileService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Fetching profile for user ID: {user.id if user else 'Unknown'}")
        logger.debug(f"Profile request data: {data}")

        if not user:
            logger.error("Profile fetch attempted without user authentication")
            return ServiceResult.failure(
                error="User not authenticated",
                status_code=401
            )

        logger.debug(
            f"Building profile data for user: {user.username} (ID: {user.id})")

        data = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "balance": str(user.balance)
        }

        logger.info(
            f"Profile data successfully retrieved for user ID: {user.id}")
        logger.debug(
            f"Profile data: id={user.id}, username={user.username}, email={user.email}, balance={user.balance}")

        return ServiceResult.success(data)
