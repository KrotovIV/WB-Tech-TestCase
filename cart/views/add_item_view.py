from ..services import AddItemService
from rest_framework.permissions import IsAuthenticated

from base.base_service_view import BaseServiceView


class AddItemView(BaseServiceView):
    """
    Обработка выхода пользователя (инвалидация refresh токена)
    """

    permission_classes = [IsAuthenticated]
    service_class = AddItemService
