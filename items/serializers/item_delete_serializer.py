from rest_framework import serializers


class ItemDeleteSerializer(serializers.Serializer):
    """
    Сериализатор для данных удаления товара
    """
    id = serializers.IntegerField(required=True)
