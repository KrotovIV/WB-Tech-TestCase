import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import ItemDeleteSerializer
from ..models import Item

logger = logging.getLogger(__name__)


class ItemDeleteService(BaseService):
    """
    Удаление товара
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Attempting to delete item. User: {user.id if user else 'Anonymous'}")

        # валидация входных данных
        serializer = ItemDeleteSerializer(data=data)
        if not serializer.is_valid():
            logger.warning(
                f"Item deletion failed validation: {serializer.errors}")
            return ServiceResult.failure(
                error=serializer.errors,
                status_code=400
            )

        item_id = serializer.validated_data['id']
        logger.debug(f"Attempting to delete item with ID: {item_id}")

        try:
            item = Item.objects.get(pk=item_id)
            item_name = item.name
            logger.debug(f"Found item: '{item_name}' (ID: {item_id})")

            item.delete()
            logger.info(
                f"Successfully deleted item '{item_name}' (ID: {item_id})")

        except Item.DoesNotExist:
            logger.error(f"Item with ID {item_id} not found for deletion")
            return ServiceResult.failure(
                error=f"Товар с id {item_id} не найден",
                status_code=404
            )

        return ServiceResult.success(
            {
                "message": f"Товар с id {item_id} успешно удален"
            },
            status_code=200
        )
