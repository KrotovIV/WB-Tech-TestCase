from ..services import UserLoginService
from base.base_service_view import BaseServiceView
from base.document_decorators import *


@doc_description('Авторизации пользователя')
@doc_parameters([
    ('username', str, 'имя пользователя', True),
    ('password', str, 'пароль', True)
])
@doc_response({
    "message": str,
    "tokens": {
        "access": str,
        "refresh": str
    }
})
class UsersLoginView(BaseServiceView):
    service_class = UserLoginService
