from rest_framework import serializers


class ItemUpdateSerializer(serializers.Serializer):
    """
    Сериализатор для данных обновления товара
    """
    id = serializers.IntegerField(required=True)
    name = serializers.CharField(max_length=255, required=True)
    description = serializers.CharField(required=True)
    price = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=True)
    stock_quantity = serializers.IntegerField(required=True)
