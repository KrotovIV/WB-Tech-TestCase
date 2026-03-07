from ..services import CartListService
from rest_framework.permissions import IsAuthenticated

from base.base_service_view import BaseServiceView


class CartListView(BaseServiceView):
    """
    Обработка выхода пользователя (инвалидация refresh токена)
    """

    permission_classes = [IsAuthenticated]
    service_class = CartListService
    allowed_methods = ['get']
