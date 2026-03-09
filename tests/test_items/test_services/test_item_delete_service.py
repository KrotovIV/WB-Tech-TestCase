from items.services.item_delete_service import ItemDeleteService
from items.models import Item


class TestItemDeleteService:

    def test_successful_delete(self, db, item):
        """Тест успешного удаления товара"""
        item_id = item.id

        service = ItemDeleteService()
        result = service.execute(data={'id': item_id})

        assert result.success is True
        assert result.status_code == 200
        assert f'id {item_id} успешно удален' in result.data['message']

        # Проверяем что товар удален из БД
        assert Item.objects.filter(id=item_id).count() == 0

    def test_delete_nonexistent_item(self, db):
        """Тест удаления несуществующего товара"""
        service = ItemDeleteService()
        result = service.execute(data={'id': 999})

        assert result.success is False
        assert result.status_code == 404
        assert 'не найден' in result.error

    def test_delete_missing_id(self, db):
        """Тест удаления без указания id"""
        service = ItemDeleteService()
        result = service.execute(data={})

        assert result.success is False
        assert result.status_code == 400
