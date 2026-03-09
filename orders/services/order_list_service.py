import logging
from base.base_service import BaseService, ServiceResult
from ..serializers.order_list_serializer import OrderListSerializer
from ..models import Order

logger = logging.getLogger(__name__)


class OrderListService(BaseService):
    """
    Сервис для получения списка заказов текущего пользователя
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(f"Fetching orders list for user {user.id}")

        # получение заказов
        orders = Order.objects.filter(
            user=user
        ).prefetch_related(
            'order_items__item'
        ).order_by('-created_at')  # Сначала новые заказы

        orders_count = orders.count()
        logger.debug(f"Found {orders_count} orders for user {user.id}")

        # Сериализация данных
        serializer = OrderListSerializer(orders, many=True)

        logger.info(
            f"Successfully retrieved {orders_count} orders for user {user.id}")

        return ServiceResult.success(
            data={
                "orders": serializer.data,
                "total_orders": orders_count
            }
        )
