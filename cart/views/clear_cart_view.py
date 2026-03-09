from ..services import ClearCartService
from rest_framework.permissions import IsAuthenticated
from base.base_service_view import BaseServiceView
from base.document_decorators import *


@doc_description('Очистка корзины')
@doc_response({
    "message": str,
    "deleted_items_count": int
})
class ClearCartView(BaseServiceView):
    permission_classes = [IsAuthenticated]
    service_class = ClearCartService
