import pytest
from django.contrib.auth import get_user_model
from items.models import Item
from decimal import Decimal

User = get_user_model()


@pytest.fixture
def user(db):
    """Создает обычного пользователя"""
    return User.objects.create_user(
        username='testuser',
        password='testpass123',
        email='test@example.com',
        first_name='Test',
        last_name='User',
        balance=Decimal('1000.00')
    )


@pytest.fixture
def admin_user(db):
    """Создает администратора"""
    return User.objects.create_superuser(
        username='admin',
        password='admin123',
        email='admin@example.com',
        first_name='Admin',
        last_name='User',
        balance=Decimal('10000.00')
    )


@pytest.fixture
def another_user(db):
    """Создает другого пользователя для тестов"""
    return User.objects.create_user(
        username='anotheruser',
        password='anotherpass123',
        email='another@example.com',
        first_name='Another',
        last_name='User',
        balance=Decimal('500.00')
    )


@pytest.fixture
def product(db):
    """Создает тестовый товар"""
    return Item.objects.create(
        name='Тестовый товар',
        description='Описание товара',
        price=100.00,
        stock=10
    )
