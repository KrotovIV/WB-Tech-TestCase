import pytest
from decimal import Decimal
from django.contrib.auth import get_user_model
from items.models import Item
from cart.models import Cart, CartItem
from orders.models import Order, OrderItem

User = get_user_model()


@pytest.fixture
def user_with_balance(db):
    """Создает пользователя с балансом"""
    user = User.objects.create_user(
        username='orderuser',
        password='testpass123',
        email='order@example.com',
        balance=Decimal('1000.00')
    )
    # Создаем корзину
    Cart.objects.create(user=user)
    return user


@pytest.fixture
def products(db):
    """Создает несколько товаров для тестов"""
    product1 = Item.objects.create(
        name='Товар 1',
        description='Описание товара 1',
        price=Decimal('100.00'),
        stock_quantity=10
    )
    product2 = Item.objects.create(
        name='Товар 2',
        description='Описание товара 2',
        price=Decimal('200.00'),
        stock_quantity=5
    )
    return [product1, product2]


@pytest.fixture
def cart_with_items(user_with_balance, products):
    """Создает корзину с товарами"""
    cart = user_with_balance.cart
    CartItem.objects.create(
        cart=cart,
        item=products[0],
        quantity=2
    )
    CartItem.objects.create(
        cart=cart,
        item=products[1],
        quantity=1
    )
    return cart


@pytest.fixture
def order(user_with_balance, products):
    """Создает заказ для пользователя"""
    order = Order.objects.create(user=user_with_balance)
    OrderItem.objects.create(
        order=order,
        item=products[0],
        quantity=2,
        full_price=200  # 100 * 2
    )
    OrderItem.objects.create(
        order=order,
        item=products[1],
        quantity=1,
        full_price=200  # 200 * 1
    )
    return order
