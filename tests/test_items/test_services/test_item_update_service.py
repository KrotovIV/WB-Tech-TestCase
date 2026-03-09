from items.services.item_update_service import ItemUpdateService
from decimal import Decimal


class TestItemUpdateService:

    def test_successful_update(self, db, item):
        """Тест успешного обновления товара"""
        update_data = {
            'id': item.id,
            'name': 'Обновленный товар',
            'description': 'Новое описание',
            'price': '1299.99',
            'stock_quantity': 20
        }

        service = ItemUpdateService()
        result = service.execute(data=update_data)

        assert result.success is True
        assert result.status_code == 200
        assert result.data['id'] == item.id
        assert result.data['message'] == "Товар успешно обновлен"

        # Проверяем обновление в БД
        item.refresh_from_db()
        assert item.name == update_data['name']
        assert item.description == update_data['description']
        assert item.price == Decimal(str(update_data['price']))
        assert item.stock_quantity == update_data['stock_quantity']

    def test_update_nonexistent_item(self, db):
        """Тест обновления несуществующего товара"""
        update_data = {
            'id': 999,
            'name': 'Обновленный товар',
            'description': 'Новое описание',
            'price': '1299.99',
            'stock_quantity': 20
        }

        service = ItemUpdateService()
        result = service.execute(data=update_data)

        assert result.success is False
        assert result.status_code == 404
        assert 'не найден' in result.error

    def test_update_missing_id(self, db, item_data):
        """Тест обновления без указания id"""
        service = ItemUpdateService()
        result = service.execute(data=item_data)

        assert result.success is False
        assert result.status_code == 400
