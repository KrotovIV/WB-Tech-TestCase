from decimal import Decimal
from django.urls import reverse
from rest_framework import status
from users.models import Transaction


class TestTransactionView:
    url = reverse('users:balance-topup')

    def test_successful_topup(self, auth_client, user, transaction_data):
        """Тест успешного пополнения баланса"""
        initial_balance = user.balance

        response = auth_client.post(self.url, transaction_data, format='json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'success'
        assert response.data['data']['message'] == "success transaction"

        # Проверяем обновление баланса
        user.refresh_from_db()
        expected_balance = initial_balance + \
            Decimal(transaction_data['amount'])
        assert user.balance == expected_balance
        assert response.data['data']['balance'] == expected_balance

        # Проверяем создание транзакции
        assert Transaction.objects.filter(
            user=user,
            amount=Decimal(transaction_data['amount'])
        ).exists()

    def test_topup_unauthenticated(self, client, transaction_data):
        """Тест пополнения баланса неавторизованным пользователем"""
        response = client.post(self.url, transaction_data, format='json')

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_topup_invalid_amount(self, auth_client):
        """Тест пополнения с невалидной суммой"""
        response = auth_client.post(
            self.url, {'amount': '-100'}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert response.data['status'] == 'error'

    def test_topup_zero_amount(self, auth_client):
        """Тест пополнения на нулевую сумму"""
        response = auth_client.post(self.url, {'amount': '0'}, format='json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_topup_string_amount(self, auth_client, user):
        """Тест пополнения с суммой в виде строки"""
        response = auth_client.post(
            self.url, {'amount': '250.75'}, format='json')

        assert response.status_code == status.HTTP_200_OK
        user.refresh_from_db()
        assert user.balance == Decimal('1250.75')

    def test_multiple_topups(self, auth_client, user):
        """Тест нескольких пополнений подряд"""
        for amount in ['100', '200', '300']:
            response = auth_client.post(
                self.url, {'amount': amount}, format='json')
            assert response.status_code == status.HTTP_200_OK

        user.refresh_from_db()
        assert user.balance == Decimal('1600.00')  # 1000 + 100 + 200 + 300
        assert Transaction.objects.filter(user=user).count() == 3
