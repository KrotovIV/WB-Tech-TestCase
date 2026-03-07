from ..services import ItemListService
from base.base_service_view import BaseServiceView


class ItemsListView(BaseServiceView):
    """
    Получение списка товаров
    """
    service_class = ItemListService
    allowed_methods = ['get']
