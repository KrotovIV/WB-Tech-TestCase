from base.base_service import BaseService, ServiceResult
from ..models import Item


class ItemListService(BaseService):
    """
    Получение списка товаров
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:

        items = Item.objects.all()

        return ServiceResult.success(
            {
                "items": items
            }
        )
