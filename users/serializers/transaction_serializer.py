from rest_framework import serializers
from decimal import Decimal


class TransactionSerializer(serializers.Serializer):
    """
    Сериализатор для данных авторизации пользователя
    """
    amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=Decimal('0.01'),
    )
