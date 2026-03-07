from base.base_service import BaseService, ServiceResult
from ..serializers import UserRegistrationSerializer
from django.contrib.auth import get_user_model
from cart.models import Cart

User = get_user_model()


class UserRegistrationService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:

        # валидация данных
        serializer = UserRegistrationSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors,
            )

        # добавление пользователя в бд
        user = User.objects.create_user(
            username=serializer.validated_data['username'],
            email=serializer.validated_data['email'],
            password=serializer.validated_data['password'],
            first_name=serializer.validated_data['first_name'],
            last_name=serializer.validated_data['last_name']
        )

        Cart.objects.create(user=user)

        # возвращение ответа
        return ServiceResult.success(
            data={
                "message": "User created successfully",
                "user_id": user.id,
                "username": user.username
            },
            status_code=201  # created
        )
