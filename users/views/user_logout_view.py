from ..services import UserLogoutService
from rest_framework.permissions import IsAuthenticated

from base.base_service_view import BaseServiceView


class UsersLogoutView(BaseServiceView):
    """
    Обработка выхода пользователя (инвалидация refresh токена)
    """

    permission_classes = [IsAuthenticated]
    service_class = UserLogoutService
