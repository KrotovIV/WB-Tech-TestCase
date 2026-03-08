from ..services import ClearCartService
from rest_framework.permissions import IsAuthenticated

from base.base_service_view import BaseServiceView


class ClearCartView(BaseServiceView):
    """
    View для очистки корзины
    """
    permission_classes = [IsAuthenticated]
    service_class = ClearCartService
