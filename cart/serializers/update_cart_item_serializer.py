from rest_framework import serializers


class UpdateCartItemSerializer(serializers.Serializer):
    """
    Сериализатор для изменения количества товара в корзине.
    """
    item_id = serializers.IntegerField(
        # поле item из выборки /cart (не порядковый id)
        required=True)
    new_amount = serializers.IntegerField(
        required=True, min_value=1)
