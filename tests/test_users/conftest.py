import pytest
from decimal import Decimal
from django.contrib.auth import get_user_model
from users.models import Transaction
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()


@pytest.fixture
def auth_client(user):
    """Возвращает авторизованный клиент для обычного пользователя"""
    client = APIClient()
    refresh = RefreshToken.for_user(user)
    client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh.access_token}')
    return client


@pytest.fixture
def another_user(db):
    """Создает другого пользователя для тестов"""
    return User.objects.create_user(
        username='anotheruser',
        password='anotherpass123',
        email='another@example.com',
        first_name='Another',
        last_name='User',
        balance=500.00
    )


@pytest.fixture
def registration_data():
    """Данные для регистрации нового пользователя"""
    return {
        'username': 'newuser',
        'email': 'newuser@example.com',
        'password': 'securepass123',
        'first_name': 'New',
        'last_name': 'User'
    }


@pytest.fixture
def login_data(user):
    """Данные для авторизации существующего пользователя"""
    return {
        'username': 'testuser',
        'password': 'testpass123'
    }


@pytest.fixture
def transaction_data():
    """Данные для пополнения баланса"""
    return {
        'amount': Decimal('500.00')
    }


@pytest.fixture
def another_user(db):
    """Создает другого пользователя для тестов"""
    return User.objects.create_user(
        username='anotheruser',
        password='anotherpass123',
        email='another@example.com',
        balance=500.00
    )


@pytest.fixture
def transaction(user, db):
    """Создает транзакцию для пользователя"""
    return Transaction.objects.create(
        user=user,
        amount=Decimal('100.00'),
        description='Test transaction'
    )
