from base.base_service import BaseService, ServiceResult
from ..serializers import ItemListSerializer
from ..models import Item


class ItemListService(BaseService):
    """
    Получение списка товаров
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:

        items = Item.objects.all()

        serializer = ItemListSerializer(items, many=True)

        return ServiceResult.success(
            {
                "items": serializer.data
            }
        )
