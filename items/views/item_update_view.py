from ..services import ItemUpdateService
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAdminUser


class ItemsUpdateView(BaseServiceView):
    """
    Получение списка товаров
    """
    service_class = ItemUpdateService
    permission_classes = [IsAdminUser]
