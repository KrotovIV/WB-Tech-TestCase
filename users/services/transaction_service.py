from base.base_service import BaseService, ServiceResult
from ..serializers import TransactionSerializer
from django.db import transaction as db_transactions
from django.contrib.auth import get_user_model
from ..models import Transaction

User = get_user_model()


class TransactionService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:

        # валидация
        serializer = TransactionSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors
            )

        amount = serializer.validated_data['amount']

        with db_transactions.atomic():
            # блокирование записи пользователя
            user = User.objects.select_for_update().get(pk=user.pk)
            user.balance += amount
            user.save()

            Transaction.objects.create(
                user=user,
                amount=amount,
                description="TopUp balance"
            )

        return ServiceResult.success(
            data={
                "message": "success transaction",
                "balance": user.balance
            }
        )
