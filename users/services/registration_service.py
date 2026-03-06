from .base import BaseService, ServiceResult
from ..serializers.user_registration_serializer import UserRegistrationSerializer


class UserRegistrationService(BaseService):
    def execute_body(self, data) -> ServiceResult:

        # валидация данных
        print(data)
        serializer = UserRegistrationSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors,
            )

        # заглушка
        return ServiceResult.success(
            {
                "message": "registration service is ready",
            },
            status_code=201
        )
