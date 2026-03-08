from ..services import AddItemService
from rest_framework.permissions import IsAuthenticated
from base.base_service_view import BaseServiceView

from base.document_decorators import *


@doc_description('Добавление товара в корзину')
@doc_parameters([
    ('id', int, 'ID категории товара', True),
    ('amount', int, 'количество товаров', True),
])
@doc_response({
    "message": "item added to cart successfully"
})
class AddItemView(BaseServiceView):
    permission_classes = [IsAuthenticated]
    service_class = AddItemService
