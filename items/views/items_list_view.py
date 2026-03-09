from ..services import ItemListService
from base.base_service_view import BaseServiceView
from base.document_decorators import *


@doc_description('Получение списка всех товаров')
@doc_response({
    "items": [{
        "id": int,
        "name": str,
        "description": str,
        "price": str,
        "stock_quantity": int,
        "created_at": str,
        "updated_at": str
    }]
})
class ItemsListView(BaseServiceView):
    """
    Получение списка товаров
    """
    service_class = ItemListService
    allowed_methods = ['get']
