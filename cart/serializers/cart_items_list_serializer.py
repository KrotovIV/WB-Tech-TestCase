from rest_framework import serializers
from ..models import CartItem


class CartItemsListSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели CartItem
    """
    class Meta:
        model = CartItem
        fields = [
            'cart',
            'item',
            'quantity'
        ]
