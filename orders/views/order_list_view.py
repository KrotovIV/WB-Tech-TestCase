from ..services import OrderListService
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAuthenticated


class OrderListView(BaseServiceView):
    """
    Получение заказов
    """
    service_class = OrderListService
    permission_classes = [IsAuthenticated]
    allowed_methods = ['get']
