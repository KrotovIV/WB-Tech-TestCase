from ..services import UserRegistrationService
from base.base_service_view import BaseServiceView
from base.document_decorators import *


@doc_description('Регистрация пользователя')
@doc_parameters([
    ('username', str, 'Имя пользователя', True),
    ('email', str, 'Адрес электронной почты', True),
    ('password', str, 'Пароль', True),
    ('first_name', str, 'Имя', True),
    ('last_name', str, 'Фамилия', True),
])
@doc_response({
    "message": str,
    "user_id": int,
    "username": str
})
class UsersRegistrationView(BaseServiceView):
    service_class = UserRegistrationService
