import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import ItemUpdateSerializer
from ..models import Item
from django.core.exceptions import ValidationError

logger = logging.getLogger(__name__)


class ItemUpdateService(BaseService):
    """
    Обновление товара
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Attempting to update item. User: {user.id if user else 'Anonymous'}")

        # валидация входных данных
        serializer = ItemUpdateSerializer(data=data)
        if not serializer.is_valid():
            logger.warning(
                f"Item update failed validation: {serializer.errors}")
            return ServiceResult.failure(
                error=serializer.errors,
                status_code=400
            )

        item_id = serializer.validated_data['id']
        logger.debug(f"Attempting to update item with ID: {item_id}")

        try:
            item = Item.objects.get(pk=item_id)
            old_values = {
                'name': item.name,
                'description': item.description,
                'price': item.price,
                'stock_quantity': item.stock_quantity
            }
            logger.debug(f"Found item: '{old_values['name']}' (ID: {item_id})")

        except Item.DoesNotExist:
            logger.error(f"Item with ID {item_id} not found for update")
            return ServiceResult.failure(
                error=f"Товар с id {item_id} не найден",
                status_code=404
            )

        # обновляем поля
        new_name = serializer.validated_data['name']
        new_description = serializer.validated_data['description']
        new_price = serializer.validated_data['price']
        new_stock_quantity = serializer.validated_data['stock_quantity']

        # Логируем изменения
        changes = []
        if old_values['name'] != new_name:
            changes.append(f"name: '{old_values['name']}' -> '{new_name}'")
        if old_values['description'] != new_description:
            changes.append("description updated")
        if old_values['price'] != new_price:
            changes.append(f"price: {old_values['price']} -> {new_price}")
        if old_values['stock_quantity'] != new_stock_quantity:
            changes.append(
                f"stock_quantity: {old_values['stock_quantity']} -> {new_stock_quantity}")

        item.name = new_name
        item.description = new_description
        item.price = new_price
        item.stock_quantity = new_stock_quantity

        try:
            item.full_clean()  # валидация модели
            item.save()

            if changes:
                logger.info(
                    f"Successfully updated item ID {item_id}: {', '.join(changes)}")
            else:
                logger.info(f"No changes detected for item ID {item_id}")

        except ValidationError as e:
            logger.warning(
                f"Item update failed validation at model level: {e.message_dict}")
            return ServiceResult.failure(
                error=e.message_dict,
                status_code=400
            )

        return ServiceResult.success(
            {
                "id": item.id,
                "message": "Товар успешно обновлен"
            }
        )
