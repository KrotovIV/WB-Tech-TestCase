from .base import BaseService, ServiceResult
from ..serializers import UserLoginSerializer


class UserLoginService(BaseService):
    def execute_body(self, data) -> ServiceResult:
        # валидация
        serializer = UserLoginSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors
            )

        # заглушка
        return ServiceResult.success(
            {
                "message": "login service run"
            }
        )
