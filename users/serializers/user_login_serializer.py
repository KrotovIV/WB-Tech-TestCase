from rest_framework import serializers


class UserLoginSerializer(serializers.Serializer):
    """
    Сериализатор для данных авторизации пользователя
    """
    username = serializers.CharField(max_length=30, required=True)
    password = serializers.CharField(
        write_only=True, min_length=8, required=True)
