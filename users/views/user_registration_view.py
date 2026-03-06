from rest_framework.views import APIView
from rest_framework.response import Response

from ..services.registration_service import UserRegistrationService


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
