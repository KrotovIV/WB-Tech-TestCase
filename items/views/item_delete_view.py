from ..services import ItemDeleteService
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAdminUser


class ItemsDeleteView(BaseServiceView):
    """
    Удаление товара
    """
    service_class = ItemDeleteService
    permission_classes = [IsAdminUser]
