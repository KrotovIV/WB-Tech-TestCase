from ..services import UserLogoutService
from rest_framework.permissions import IsAuthenticated
from base.document_decorators import *
from base.base_service_view import BaseServiceView


@doc_description('Выход пользоватлея (инвалидация refresh токена)')
@doc_parameters([
    ('refresh', str, 'refresh-токен', True),
])
@doc_response({
    "message": str,
})
class UsersLogoutView(BaseServiceView):
    permission_classes = [IsAuthenticated]
    service_class = UserLogoutService
