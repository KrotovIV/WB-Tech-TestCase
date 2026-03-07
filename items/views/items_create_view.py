from ..services import ItemCreateService
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAdminUser


class ItemsCreateView(BaseServiceView):
    """
    Создание товара
    """
    service_class = ItemCreateService
    permission_classes = [IsAdminUser]
