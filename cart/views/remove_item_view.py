from rest_framework.permissions import IsAuthenticated
from base.base_service_view import BaseServiceView
from ..services import RemoveItemService


class RemoveItemView(BaseServiceView):
    """
    View для удаления товара из корзины
    """
    permission_classes = [IsAuthenticated]
    service_class = RemoveItemService
