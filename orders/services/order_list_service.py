from base.base_service import BaseService, ServiceResult
from ..serializers.order_list_serializer import OrderListSerializer
from ..models import Order


class OrderListService(BaseService):
    """
    Сервис для получения списка заказов текущего пользователя
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # получение заказов
        orders = Order.objects.filter(
            user=user
        ).prefetch_related(
            'order_items__item'
        ).order_by('-created_at')  # Сначала новые заказы

        # Сериализация данных
        serializer = OrderListSerializer(orders, many=True)

        return ServiceResult.success(
            data={
                "orders": serializer.data,
                "total_orders": orders.count()
            }
        )
