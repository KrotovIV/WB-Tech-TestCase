from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated


from ..services import UserProfileService


class UserProfileView(APIView):
    """
    Обработка профиля пользователя
    """

    permission_classes = [IsAuthenticated]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.profile_service = UserProfileService()

    def get(self, request):
        result = self.profile_service.execute(request.user)

        return Response(
            data=result.to_response(),
            status=result.status_code
        )
