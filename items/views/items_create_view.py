from ..services import ItemCreateService
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAdminUser
from base.document_decorators import *


@doc_description('Создание товара. Доступно только администратору')
@doc_parameters([
    ('name', str, 'название товара', True),
    ('description', str, 'описание товара', True),
    ('price', float, 'стоимость единицы товара', True),
    ('stock_quantity', int, 'налицие товара на складе (штук)', True)
])
@doc_response({
    "id": int
})
class ItemsCreateView(BaseServiceView):
    """
    Создание товара
    """
    service_class = ItemCreateService
    permission_classes = [IsAdminUser]
