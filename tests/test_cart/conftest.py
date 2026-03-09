import pytest
from decimal import Decimal
from django.contrib.auth import get_user_model
from cart.models import Cart, CartItem
from items.models import Item

User = get_user_model()


@pytest.fixture
def user_with_cart(db):
    """Создает пользователя с корзиной"""
    user = User.objects.create_user(
        username='cartuser',
        password='testpass123',
        email='cart@example.com',
        balance=Decimal('1000.00')
    )
    from cart.models import Cart
    Cart.objects.create(user=user)
    return user


@pytest.fixture
def product(db):
    """Создает тестовый товар"""
    return Item.objects.create(
        name='Тестовый товар',
        description='Описание товара',
        price=Decimal('100.00'),
        stock_quantity=10
    )


@pytest.fixture
def another_product(db):
    """Создает другой тестовый товар"""
    return Item.objects.create(
        name='Другой товар',
        description='Описание другого товара',
        price=Decimal('200.00'),
        stock_quantity=5
    )


@pytest.fixture
def cart_with_item(user_with_cart, product):
    """Создает корзину с одним товаром"""
    cart = user_with_cart.cart
    CartItem.objects.create(
        cart=cart,
        item=product,
        quantity=3
    )
    return cart


@pytest.fixture
def update_data(product):
    """Данные для обновления количества товара"""
    return {
        'item_id': product.id,
        'new_amount': 5
    }


@pytest.fixture
def remove_data(product):
    """Данные для удаления товара"""
    return {
        'id': product.id
    }
