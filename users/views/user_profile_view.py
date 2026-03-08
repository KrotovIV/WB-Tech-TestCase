from rest_framework.permissions import IsAuthenticated
from base.base_service_view import BaseServiceView
from base.document_decorators import *
from ..services import UserProfileService


@doc_description('Получение профиля')
@doc_response({
    "id": int,
    "username": str,
    "email": str,
    "first_name": str,
    "last_name": str,
    "balance": str
})
class UserProfileView(BaseServiceView):
    permission_classes = [IsAuthenticated]
    service_class = UserProfileService
    allowed_methods = ['get']
