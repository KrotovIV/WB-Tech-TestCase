from base.base_service import BaseService, ServiceResult


class CreateOrderServcie(BaseService):
    """
    Создание заказа из корзины
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # заглушка
        return ServiceResult.success(

        )
