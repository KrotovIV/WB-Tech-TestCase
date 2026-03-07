from rest_framework import serializers


class UserLogoutSerializer(serializers.Serializer):
    """
    Сериализатор для выхода пользователя
    """
    refresh = serializers.CharField(required=True)
