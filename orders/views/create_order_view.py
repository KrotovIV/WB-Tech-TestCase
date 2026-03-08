from ..services import CreateOrderServcie
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAuthenticated


class CreateOrderView(BaseServiceView):
    """
    Удаление товара
    """
    service_class = CreateOrderServcie
    permission_classes = [IsAuthenticated]
