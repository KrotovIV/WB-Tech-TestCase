from django.core.management.base import BaseCommand
from users.serializers import UserRegistrationSerializer
from django.contrib.auth import get_user_model
from cart.models import Cart

User = get_user_model()


class Command(BaseCommand):
    help = 'Утилита для создания админа'

    def add_arguments(self, parser):
        parser.add_argument('--username', required=True,
                            help='Имя пользователя')
        parser.add_argument('--email', required=True, help='Адрес почты')
        parser.add_argument('--password', required=True, help='Пароль')
        parser.add_argument('--first_name', help='Имя')
        parser.add_argument('--last_name', help='Фамилия')

    def handle(self, *args, **options):
        data = {
            "username": options['username'],
            "email": options['email'],
            "password": options['password'],
            "first_name": options.get('first_name', ''),
            "last_name": options.get('last_name', '')
        }

        # валидация данных
        serializer = UserRegistrationSerializer(data=data)
        if not serializer.is_valid():
            self.stderr.write(f"error: {serializer.errors}")
            return

        # добавление пользователя в бд
        user = User.objects.create_superuser(
            username=serializer.validated_data['username'],
            email=serializer.validated_data['email'],
            password=serializer.validated_data['password'],
            first_name=serializer.validated_data.get('first_name', ''),
            last_name=serializer.validated_data.get('last_name', '')
        )

        # добавление корзины для пользователя
        Cart.objects.create(user=user)

        self.stdout.write(f"Пользователь {options['username']} успешно создан")
