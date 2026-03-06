from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .services.registration_service import UserRegistrationService


class TestUsersView(APIView):
    """
    Тестовый view для проверки работы прилоежиня users
    """

    def get(self, request):
        data = {
            "message": "users app is working"
        }

        return Response(data=data, status=status.HTTP_200_OK)


class UsersRegistrationView(APIView):
    """
    Обработка регистрации пользователя
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.registration_service = UserRegistrationService()

    def post(self, request):
        result = self.registration_service.execute(request.data)

        return Response(
            data=result.to_response(),
            status=result.status_code
        )
