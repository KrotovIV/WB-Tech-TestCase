import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import ItemCreateSerializer
from ..models import Item

logger = logging.getLogger(__name__)


class ItemCreateService(BaseService):
    """
    Создание нового товара
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Attempting to create new item. User: {user.id if user else 'Anonymous'}")

        # валидация
        serializer = ItemCreateSerializer(data=data)
        if not serializer.is_valid():
            logger.warning(
                f"Item creation failed validation: {serializer.errors}")
            return ServiceResult.failure(
                error=serializer.errors
            )

        name = serializer.validated_data['name']
        description = serializer.validated_data['description']
        price = serializer.validated_data['price']
        stock_quantity = serializer.validated_data['stock_quantity']

        logger.debug(
            f"Creating item with name='{name}', price={price}, stock_quantity={stock_quantity}")

        item = Item.objects.create(
            name=name,
            description=description,
            price=price,
            stock_quantity=stock_quantity
        )

        logger.info(
            f"Successfully created item with ID: {item.id}, name: '{name}'")

        return ServiceResult.success(
            {
                "id": item.id
            }
        )
