from decimal import Decimal
from items.services.item_create_service import ItemCreateService
from items.models import Item


class TestItemCreateService:

    def test_successful_create(self, db, item_data):
        """Тест успешного создания товара"""
        service = ItemCreateService()
        result = service.execute(data=item_data)

        assert result.success is True
        assert result.status_code == 200
        assert 'id' in result.data

        # Проверяем что товар создан в БД
        item = Item.objects.get(id=result.data['id'])
        assert item.name == item_data['name']
        assert item.description == item_data['description']
        assert item.price == Decimal(str(item_data['price']))
        assert item.stock_quantity == item_data['stock_quantity']

    def test_create_missing_fields(self, db):
        """Тест создания с отсутствующими полями"""
        service = ItemCreateService()
        result = service.execute(data={})

        assert result.success is False
        assert result.status_code == 400
        response = result.to_response()
        assert response['status'] == 'error'
        assert 'message' in response

    def test_create_invalid_price(self, db, item_data):
        """Тест создания с невалидной ценой"""
        item_data['price'] = '-100'

        service = ItemCreateService()
        result = service.execute(data=item_data)

        assert result.success is False
        assert result.status_code == 400
