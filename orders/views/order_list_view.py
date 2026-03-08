from ..services import OrderListService
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAuthenticated
from base.document_decorators import *


@doc_description('Получение списка заказов пользователя')
@doc_response({
    "total_orders": int,
    "orders": [{
        "id": int,
        "created_at": str,
        "order_items": [{
            "id": int,
            "item": int,  # id товара
            "item_name": str,
            "item_price": str,
            "quantity": int,
            "full_price": int
        }],
        "total_price": int,
        "items_count": int
    }]
})
class OrderListView(BaseServiceView):
    service_class = OrderListService
    permission_classes = [IsAuthenticated]
    allowed_methods = ['get']
