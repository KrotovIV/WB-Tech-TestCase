from rest_framework import serializers


class AddItemSerializer(serializers.Serializer):
    """
    Сериализатор для добавления товара в корзину
    """
    id = serializers.IntegerField(required=True)
    amount = serializers.IntegerField(required=True)
