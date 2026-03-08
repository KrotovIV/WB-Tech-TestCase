from rest_framework import serializers
from ..models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    """
    Сериализатор для элементов заказа
    """
    item_name = serializers.CharField(source='item.name', read_only=True)
    item_price = serializers.DecimalField(
        source='item.price', read_only=True, max_digits=10, decimal_places=2)

    class Meta:
        model = OrderItem
        fields = [
            'id',
            'item',
            'item_name',
            'item_price',
            'quantity',
            'full_price'
        ]


class OrderListSerializer(serializers.ModelSerializer):
    """
    Сериализатор для списка заказов
    """
    order_items = OrderItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()
    items_count = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = [
            'id',
            'created_at',
            'updated_at',
            'order_items',
            'total_price',
            'items_count'
        ]

    def get_total_price(self, obj):
        """Получение общей суммы заказа"""
        return sum(item.full_price for item in obj.order_items.all())

    def get_items_count(self, obj):
        """Получение общего количества товаров в заказе"""
        return sum(item.quantity for item in obj.order_items.all())
