from base.base_service import BaseService, ServiceResult
from ..serializers import ItemCreateSerializer
from ..models import Item


class ItemCreateService(BaseService):
    """
    Получение списка товаров
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # валидация
        serializer = ItemCreateSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors
            )

        name = serializer.validated_data['name']
        description = serializer.validated_data['description']
        price = serializer.validated_data['price']
        stock_quantity = serializer.validated_data['stock_quantity']

        item = Item.objects.create(
            name=name,
            description=description,
            price=price,
            stock_quantity=stock_quantity
        )

        return ServiceResult.success(
            {
                "id": item.id
            }
        )
