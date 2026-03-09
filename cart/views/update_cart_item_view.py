from ..services import UpdateCartItemService
from rest_framework.permissions import IsAuthenticated
from base.base_service_view import BaseServiceView
from base.document_decorators import *


@doc_description('Изменение количества товара в корзине')
@doc_parameters([
    # поле item из выборки /cart (не порядковый id)
    ('item_id', int, 'ID категории товара', True),
    ('new_amount', int, 'новое количество товара', True),
])
@doc_response({
    "message": "Cart item updated successfully",
    "cart_item_id": int,
    "item_id": int,
    "new_amount": int
})
class UpdateCartItemView(BaseServiceView):
    permission_classes = [IsAuthenticated]
    service_class = UpdateCartItemService
