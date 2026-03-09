import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import TransactionSerializer
from django.db import transaction as db_transactions
from django.contrib.auth import get_user_model
from ..models import Transaction

User = get_user_model()

# Создаем логгер для приложения users
logger = logging.getLogger('users')


class TransactionService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:

        logger.info(
            f"Starting transaction execution for user {user.pk if user else 'Unknown'}")
        logger.debug(f"Transaction data: {data}")

        # валидация
        serializer = TransactionSerializer(data=data)
        if not serializer.is_valid():
            logger.warning(
                f"Transaction validation failed for user {user.pk if user else 'Unknown'}: {serializer.errors}")
            return ServiceResult.failure(
                error=serializer.errors
            )

        amount = serializer.validated_data['amount']
        logger.info(
            f"Valid transaction data for user {user.pk}: amount={amount}")

        with db_transactions.atomic():
            # блокирование записи пользователя
            logger.debug(f"Locking user record for user {user.pk}")
            user = User.objects.select_for_update().get(pk=user.pk)

            old_balance = user.balance
            user.balance += amount
            user.save()

            logger.info(
                f"User {user.pk} balance updated: {old_balance} -> {user.balance}")

            Transaction.objects.create(
                user=user,
                amount=amount,
                description="TopUp balance"
            )
            logger.debug(
                f"Transaction record created for user {user.pk}, amount={amount}")

        logger.info(f"Transaction successfully completed for user {user.pk}")
        return ServiceResult.success(
            data={
                "message": "success transaction",
                "balance": user.balance
            }
        )
