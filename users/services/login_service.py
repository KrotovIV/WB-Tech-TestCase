from base.base_service import BaseService, ServiceResult
from ..serializers import UserLoginSerializer
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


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

        user = authenticate(username=username, password=password)

        if not user:
            return ServiceResult.failure(
                error='Wrong username or password',
                status_code=401
            )

        if not user.is_active:
            return ServiceResult.failure(
                error='User is deactivated',
                status_code=403
            )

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
