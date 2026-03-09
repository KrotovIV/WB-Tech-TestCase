import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import UserRegistrationSerializer
from django.contrib.auth import get_user_model
from cart.models import Cart
from django.db import IntegrityError, transaction

User = get_user_model()

# Создаем логгер для приложения users
logger = logging.getLogger('users')


class UserRegistrationService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info("Starting user registration process")
        # логируем все кроме пароля
        logger.debug(
            f"Registration data received: {{k: v for k, v in data.items() if k != 'password'}}")

        # валидация данных
        serializer = UserRegistrationSerializer(data=data)
        if not serializer.is_valid():
            logger.warning(
                f"Registration validation failed: {serializer.errors}")
            return ServiceResult.failure(
                error=serializer.errors,
            )

        logger.info("Registration data validation successful")
        validated_data = serializer.validated_data
        logger.debug(
            f"Validated data: username={validated_data.get('username')}, email={validated_data.get('email')}")

        try:
            with transaction.atomic():
                # добавление пользователя в бд
                logger.info(
                    f"Creating new user with username: {validated_data['username']}")
                user = User.objects.create_user(
                    username=validated_data['username'],
                    email=validated_data['email'],
                    password=validated_data['password'],
                    first_name=validated_data['first_name'],
                    last_name=validated_data['last_name']
                )
                logger.info(f"User created successfully with ID: {user.id}")

                logger.debug(f"Creating cart for user ID: {user.id}")
                Cart.objects.create(user=user)
                logger.debug(f"Cart created for user ID: {user.id}")

                # возвращение ответа
                logger.info(
                    f"Registration completed successfully for user: {user.username} (ID: {user.id})")
                return ServiceResult.success(
                    data={
                        "message": "User created successfully",
                        "user_id": user.id,
                        "username": user.username
                    },
                    status_code=201  # created
                )
        except IntegrityError as e:
            logger.error(f"IntegrityError during registration: {str(e)}")
            # Обрабатываем ошибку уникальности
            if 'username' in str(e):
                error_msg = 'User with this username already exists'
                logger.warning(
                    f"Duplicate username attempt: {validated_data.get('username')}")
            elif 'email' in str(e):
                error_msg = 'User with this email already exists'
                logger.warning(
                    f"Duplicate email attempt: {validated_data.get('email')}")
            else:
                error_msg = 'Database integrity error'
                logger.error(f"Unknown integrity error: {str(e)}")

            return ServiceResult.failure(
                error=error_msg,
                status_code=400
            )
        except Exception as e:
            logger.error(
                f"Unexpected error during registration: {str(e)}", exc_info=True)
            return ServiceResult.failure(
                error=str(e),
                status_code=400
            )
