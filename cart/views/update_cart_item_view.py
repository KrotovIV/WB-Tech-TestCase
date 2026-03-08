from ..services import UpdateCartItemService
from rest_framework.permissions import IsAuthenticated

from base.base_service_view import BaseServiceView


class UpdateCartItemView(BaseServiceView):
    """
    View для изменения количества товара в корзине.
    """
    permission_classes = [IsAuthenticated]
    service_class = UpdateCartItemService
