from rest_framework import serializers


class RemoveItemSerializer(serializers.Serializer):
    """
    Сериализатор для удаления товара из корзины
    """
    id = serializers.IntegerField(
        required=True)  # поле item из выборки /cart (не порядковый id)
