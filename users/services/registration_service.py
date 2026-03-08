from base.base_service import BaseService, ServiceResult
from ..serializers import UserRegistrationSerializer
from django.contrib.auth import get_user_model
from cart.models import Cart
from django.db import IntegrityError, transaction

User = get_user_model()


class UserRegistrationService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # валидация данных
        serializer = UserRegistrationSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors,
            )

        try:
            with transaction.atomic():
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
        except IntegrityError as e:
            # Обрабатываем ошибку уникальности
            if 'username' in str(e):
                error_msg = 'User with this username already exists'
            elif 'email' in str(e):
                error_msg = 'User with this email already exists'
            else:
                error_msg = 'Database integrity error'

            return ServiceResult.failure(
                error=error_msg,
                status_code=400
            )
        except Exception as e:
            return ServiceResult.failure(
                error=str(e),
                status_code=400
            )
