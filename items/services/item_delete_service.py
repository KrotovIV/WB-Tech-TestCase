from base.base_service import BaseService, ServiceResult
from ..serializers import ItemDeleteSerializer
from ..models import Item


class ItemDeleteService(BaseService):
    """
    Удаление товара
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # валидация входных данных
        serializer = ItemDeleteSerializer(data=data)
        if not serializer.is_valid():
            return ServiceResult.failure(
                error=serializer.errors,
                status_code=400
            )

        item_id = serializer.validated_data['id']

        try:
            item = Item.objects.get(pk=item_id)
            item.delete()
        except Item.DoesNotExist:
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
