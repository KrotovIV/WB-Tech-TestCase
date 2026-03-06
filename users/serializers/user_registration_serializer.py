from rest_framework import serializers


class UserRegistrationSerializer(serializers.Serializer):
    """
    Сериализатор для данных регистрации пользователя
    """
    username = serializers.CharField(max_length=30, required=True)
    email = serializers.EmailField(required=True)
    password = serializers.CharField(
        write_only=True, min_length=8, required=True)
    first_name = serializers.CharField(required=True)
    last_name = serializers.CharField(required=True)
