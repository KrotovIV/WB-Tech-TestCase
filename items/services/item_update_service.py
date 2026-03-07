from base.base_service import BaseService, ServiceResult
from ..serializers import ItemUpdateSerializer
from ..models import Item
from django.core.exceptions import ValidationError


class ItemUpdateService(BaseService):
    """
    Обновление товара
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # валидация входных данных
        serializer = ItemUpdateSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors,
                status_code=400
            )

        try:
            item_id = serializer.validated_data['id']
            item = Item.objects.get(pk=item_id)
        except Item.DoesNotExist:
            return ServiceResult.failure(
                error=f"Товар с id {item_id} не найден",
                status_code=404
            )

        # обновляем поля
        item.name = serializer.validated_data['name']
        item.description = serializer.validated_data['description']
        item.price = serializer.validated_data['price']
        item.stock_quantity = serializer.validated_data['stock_quantity']

        try:
            item.full_clean()  # валидация модели
            item.save()
        except ValidationError as e:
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
