import pytest
from decimal import Decimal
from items.models import Item


@pytest.fixture
def item_data():
    """Данные для создания товара"""
    return {
        'name': 'Тестовый товар',
        'description': 'Описание тестового товара',
        'price': '999.99',
        'stock_quantity': 10
    }


@pytest.fixture
def item(db):
    """Создает тестовый товар"""
    return Item.objects.create(
        name='Существующий товар',
        description='Описание существующего товара',
        price=Decimal('499.99'),
        stock_quantity=5
    )


@pytest.fixture
def another_item(db):
    """Создает другой тестовый товар"""
    return Item.objects.create(
        name='Другой товар',
        description='Описание другого товара',
        price=Decimal('299.99'),
        stock_quantity=3
    )
