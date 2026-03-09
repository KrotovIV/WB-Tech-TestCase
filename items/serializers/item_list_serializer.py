from rest_framework import serializers
from ..models import Item


class ItemListSerializer(serializers.ModelSerializer):
    """
    Сериализатор для модели Item
    """
    class Meta:
        model = Item
        fields = [
            'id',
            'name',
            'description',
            'price',
            'stock_quantity',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
