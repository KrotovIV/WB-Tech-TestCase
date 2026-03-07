from rest_framework.permissions import IsAuthenticated
from base.base_service_view import BaseServiceView

from ..services import UserProfileService


class UserProfileView(BaseServiceView):
    """
    Обработка профиля пользователя
    """

    permission_classes = [IsAuthenticated]
    service_class = UserProfileService
    allowed_methods = ['get']
