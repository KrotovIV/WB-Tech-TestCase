import pytest
from decimal import Decimal
from users.services.transaction_service import TransactionService
from users.models import Transaction
from django.contrib.auth import get_user_model

User = get_user_model()


class TestTransactionService:

    def test_successful_topup(self, db, transaction_data):
        """Тест успешного пополнения баланса"""
        user = User.objects.create_user(
            username='testuser_success',
            password='testpass123',
            email='success@example.com',
            balance=Decimal('1000.00')
        )
        initial_balance = user.balance
        amount = Decimal(transaction_data['amount'])

        service = TransactionService()
        result = service.execute(user=user, data=transaction_data)

        assert result.success is True
        assert result.status_code == 200
        assert result.data['message'] == "success transaction"

        # Проверяем обновленный баланс
        user.refresh_from_db()
        expected_balance = initial_balance + amount
        assert user.balance == expected_balance
        assert Decimal(result.data['balance']) == expected_balance

        # Проверяем создание транзакции
        assert Transaction.objects.filter(
            user=user,
            amount=amount,
            description="TopUp balance"
        ).exists()

    def test_topup_without_user(self, db, transaction_data):
        """Тест пополнения без указания пользователя"""
        service = TransactionService()
        result = service.execute(user=None, data=transaction_data)

        assert result.success is False
        response = result.to_response()
        assert response['status'] == 'error'
        assert 'message' in response

    def test_topup_invalid_amount(self, db):
        """Тест пополнения с невалидной суммой"""
        # Создаем пользователя для этого теста
        user = User.objects.create_user(
            username='testuser_invalid',
            password='testpass123',
            email='invalid@example.com',
            balance=Decimal('1000.00')
        )

        invalid_data = {'amount': '-100.00'}

        service = TransactionService()
        result = service.execute(user=user, data=invalid_data)

        assert result.success is False
        assert result.status_code == 400
        response = result.to_response()
        assert response['status'] == 'error'
        assert 'message' in response

        # Проверяем, что баланс не изменился
        user.refresh_from_db()
        assert user.balance == Decimal('1000.00')

    def test_topup_zero_amount(self, db):
        """Тест пополнения на нулевую сумму"""
        # Создаем пользователя для этого теста
        user = User.objects.create_user(
            username='testuser_zero',
            password='testpass123',
            email='zero@example.com',
            balance=Decimal('1000.00')
        )

        invalid_data = {'amount': '0'}

        service = TransactionService()
        result = service.execute(user=user, data=invalid_data)

        assert result.success is False
        assert result.status_code == 400

        # Проверяем, что баланс не изменился
        user.refresh_from_db()
        assert user.balance == Decimal('1000.00')

    def test_topup_string_amount(self, db):
        """Тест пополнения с суммой в виде строки"""
        # Создаем пользователя для этого теста
        user = User.objects.create_user(
            username='testuser_string',
            password='testpass123',
            email='string@example.com',
            balance=Decimal('1000.00')
        )

        data = {'amount': '250.75'}

        service = TransactionService()
        result = service.execute(user=user, data=data)

        assert result.success is True
        user.refresh_from_db()
        assert user.balance == Decimal('1250.75')

    def test_topup_creates_transaction_record(self, db, transaction_data):
        """Тест создания записи транзакции при пополнении"""
        # Создаем пользователя для этого теста
        user = User.objects.create_user(
            username='testuser_transaction',
            password='testpass123',
            email='transaction@example.com',
            balance=Decimal('1000.00')
        )

        service = TransactionService()
        result = service.execute(user=user, data=transaction_data)

        transaction = Transaction.objects.filter(user=user).latest('timestamp')
        assert transaction.amount == Decimal(transaction_data['amount'])
        assert transaction.description == "TopUp balance"
        assert transaction.user == user

    @pytest.mark.skip(reason="Concurrency tests require special database setup")
    def test_concurrent_topups(self, db, transaction_data):
        """Тест конкурентных пополнений баланса (пропущен)"""
        pass
