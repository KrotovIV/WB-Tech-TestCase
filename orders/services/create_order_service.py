from base.base_service import BaseService, ServiceResult
from django.contrib.auth import get_user_model


class CreateOrderServcie(BaseService):
    """
    Создание заказа из корзины
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        balance = user.balance
        # заглушка
        return ServiceResult.success(
            data={'balance': balance}
        )
