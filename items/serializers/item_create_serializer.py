from rest_framework import serializers
from decimal import Decimal


class ItemCreateSerializer(serializers.Serializer):
    """
    Сериализатор для данных создания товара
    """
    name = serializers.CharField(max_length=255, required=True)
    description = serializers.CharField(required=True)
    price = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        required=True,
        min_value=Decimal('0.01')  # Добавляем минимальное значение
    )
    stock_quantity = serializers.IntegerField(
        required=True,
        min_value=0  # Добавляем минимальное значение
    )

    def validate_price(self, value):
        """Дополнительная валидация цены"""
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0")
        return value

    def validate_stock_quantity(self, value):
        """Дополнительная валидация количества"""
        if value < 0:
            raise serializers.ValidationError(
                "Stock quantity cannot be negative")
        return value
