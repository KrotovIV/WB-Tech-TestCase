import pytest
from decimal import Decimal
from django.contrib.auth import get_user_model
from users.models import Transaction

User = get_user_model()


class TestUserModel:
    def test_create_user(self, db):
        """Тест создания обычного пользователя"""
        user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com',
            first_name='Test',
            last_name='User',
            balance=Decimal('100.00')
        )

        assert user.username == 'testuser'
        assert user.email == 'test@example.com'
        assert user.first_name == 'Test'
        assert user.last_name == 'User'
        assert user.balance == Decimal('100.00')
        assert user.check_password('testpass123')
        assert not user.is_staff
        assert not user.is_superuser

    def test_create_superuser(self, db):
        """Тест создания суперпользователя"""
        admin = User.objects.create_superuser(
            username='admin',
            password='admin123',
            email='admin@example.com'
        )

        assert admin.is_staff
        assert admin.is_superuser
        assert admin.balance == Decimal('0')  # значение по умолчанию

    def test_user_str_method(self, user):
        """Тест строкового представления пользователя"""
        assert str(user) == user.username

    def test_user_balance_default(self, db):
        """Тест значения баланса по умолчанию"""
        user = User.objects.create_user(
            username='defaultuser',
            password='testpass123'
        )
        assert user.balance == Decimal('0')


class TestTransactionModel:
    def test_create_transaction(self, user):
        """Тест создания транзакции"""
        transaction = Transaction.objects.create(
            user=user,
            amount=Decimal('150.50'),
            description='Test transaction'
        )

        assert transaction.user == user
        assert transaction.amount == Decimal('150.50')
        assert transaction.description == 'Test transaction'
        assert transaction.timestamp is not None

    def test_transaction_ordering(self, user):
        """Тест сортировки транзакций (сначала новые)"""
        t1 = Transaction.objects.create(
            user=user,
            amount=Decimal('100.00'),
            description='First'
        )
        t2 = Transaction.objects.create(
            user=user,
            amount=Decimal('200.00'),
            description='Second'
        )

        transactions = Transaction.objects.all()
        assert transactions[0] == t2  # сначала новая
        assert transactions[1] == t1

    def test_transaction_str_method(self, transaction):
        """Тест строкового представления транзакции"""
        expected = f"{transaction.user.username} - {transaction.amount} - {transaction.timestamp}"
        assert str(transaction) == expected

    def test_transaction_blank_description(self, user):
        """Тест создания транзакции без описания"""
        transaction = Transaction.objects.create(
            user=user,
            amount=Decimal('100.00')
        )
        assert transaction.description == ""
