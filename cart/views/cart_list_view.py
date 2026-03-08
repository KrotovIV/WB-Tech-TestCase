from ..services import CartListService
from rest_framework.permissions import IsAuthenticated
from base.document_decorators import *
from base.base_service_view import BaseServiceView


@doc_description('Получение списка товаров из корзины')
@doc_response({"items": [{"cart": int, "item": int, "quantity": int}]})
class CartListView(BaseServiceView):
    permission_classes = [IsAuthenticated]
    service_class = CartListService
    allowed_methods = ['get']
