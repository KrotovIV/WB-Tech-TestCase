from rest_framework.permissions import IsAuthenticated
from base.base_service_view import BaseServiceView
from ..services import RemoveItemService
from base.document_decorators import *


@doc_description('Удаление товара из корзины')
@doc_parameters([
    # поле item из выборки /cart (не порядковый id)
    ('id', int, 'ID категории товара', True),
])
@doc_response({
    "message": "Item removed from cart successfully",
    "item_id": int
})
class RemoveItemView(BaseServiceView):
    permission_classes = [IsAuthenticated]
    service_class = RemoveItemService
