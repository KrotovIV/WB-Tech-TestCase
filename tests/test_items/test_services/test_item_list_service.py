from items.services.items_list_service import ItemListService


class TestItemListService:

    def test_list_all_items(self, db, item, another_item):
        """Тест получения списка всех товаров"""
        service = ItemListService()
        result = service.execute()

        assert result.success is True
        assert result.status_code == 200
        assert 'items' in result.data
        assert len(result.data['items']) == 2

        # Проверяем структуру первого товара
        first_item = result.data['items'][0]
        assert 'id' in first_item
        assert 'name' in first_item
        assert 'description' in first_item
        assert 'price' in first_item
        assert 'stock_quantity' in first_item

    def test_list_empty_items(self, db):
        """Тест получения списка когда нет товаров"""
        service = ItemListService()
        result = service.execute()

        assert result.success is True
        assert 'items' in result.data
        assert len(result.data['items']) == 0
