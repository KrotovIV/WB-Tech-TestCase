from ..services import UserLoginService
from base.base_service_view import BaseServiceView


class UsersLoginView(BaseServiceView):
    """
    Обработка авторизации пользователя
    """
    service_class = UserLoginService
