from ..services import CreateOrderServcie
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAuthenticated
from base.document_decorators import *


@doc_description('Создание заказа из корзины')
@doc_response({
    "order_id": int,
    "created_at": str,
    "total_amount": float,
    "new_balance": float,
    "items": [{
        "item_name": str,
        "quantity": int,
        "price_per_item": float,
        "total_price": float
    }]
})
class CreateOrderView(BaseServiceView):
    service_class = CreateOrderServcie
    permission_classes = [IsAuthenticated]
