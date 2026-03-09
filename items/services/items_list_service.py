import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import ItemListSerializer
from ..models import Item

logger = logging.getLogger(__name__)


class ItemListService(BaseService):
    """
    Получение списка товаров
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Fetching items list. User: {user.id if user else 'Anonymous'}")

        items = Item.objects.all()
        items_count = items.count()

        logger.debug(f"Found {items_count} items in database")

        serializer = ItemListSerializer(items, many=True)

        logger.info(f"Successfully retrieved {items_count} items")

        return ServiceResult.success(
            {
                "items": serializer.data
            }
        )
