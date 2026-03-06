from rest_framework.views import APIView
from rest_framework.response import Response

from ..services import UserLoginService


class UsersLoginView(APIView):
    """
    Обработка авторизации пользователя
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.login_service = UserLoginService()

    def post(self, request):
        result = self.login_service.execute(request.data)

        return Response(
            data=result.to_response(),
            status=result.status_code
        )
