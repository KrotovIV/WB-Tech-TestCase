from rest_framework.views import APIView
from rest_framework.response import Response

from ..services import UserLogoutService
from rest_framework.permissions import IsAuthenticated


class UsersLogoutView(APIView):
    """
    Обработка выхода пользователя (инвалидация refresh токена)
    """

    permission_classes = [IsAuthenticated]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.login_service = UserLogoutService()

    def post(self, request):
        result = self.login_service.execute(request.data)

        return Response(
            data=result.to_response(),
            status=result.status_code
        )
