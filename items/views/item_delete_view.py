from ..services import ItemDeleteService
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAdminUser
from base.document_decorators import *


@doc_description('Удаление товара. Доступно только администратору')
@doc_parameters([
    ('id', int, 'ID категории товара', True)
])
@doc_response({
    "message": str,
})
class ItemsDeleteView(BaseServiceView):
    service_class = ItemDeleteService
    permission_classes = [IsAdminUser]
