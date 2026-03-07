from ..services import UserRegistrationService
from base.base_service_view import BaseServiceView


class UsersRegistrationView(BaseServiceView):
    """
    Обработка регистрации пользователя
    """
    service_class = UserRegistrationService
