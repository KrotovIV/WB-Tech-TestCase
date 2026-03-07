from .base import BaseService, ServiceResult
from ..serializers import TransactionSerializer


class TransactionService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:

        # валидация
        serializer = TransactionSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors
            )

        print(data)
        print(user.pk)

        # заглушка
        return ServiceResult.success(
            data={"message": "success transaction"}
        )
