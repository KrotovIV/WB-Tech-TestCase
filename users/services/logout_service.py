from base.base_service import BaseService, ServiceResult
from ..serializers import UserLogoutSerializer
from rest_framework_simplejwt.tokens import RefreshToken


class UserLogoutService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # валидация
        serializer = UserLogoutSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors
            )

        refresh_token = serializer.validated_data['refresh']

        token = RefreshToken(refresh_token)
        token.blacklist()

        return ServiceResult.success(
            {
                "message": "Successfully logged out",
            }
        )
