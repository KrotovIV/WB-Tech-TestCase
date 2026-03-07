from rest_framework import serializers


class TransactionSerializer(serializers.Serializer):
    """
    Сериализатор для данных авторизации пользователя
    """
    amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=0.01,
    )
