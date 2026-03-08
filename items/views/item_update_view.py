from ..services import ItemUpdateService
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAdminUser
from base.document_decorators import *


@doc_description('Обновление товара. Доступно только администратору')
@doc_parameters([
    ('id', int, 'ID категории товара', True),
    ('name', str, 'название товара', True),
    ('description', str, 'описание товара', True),
    ('price', float, 'стоимость единицы товара', True),
    ('stock_quantity', int, 'налицие товара на складе (штук)', True)
])
@doc_response({
    "id": int,
    "message": str,
})
class ItemsUpdateView(BaseServiceView):
    service_class = ItemUpdateService
    permission_classes = [IsAdminUser]
