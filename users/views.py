from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class TestUsersView(APIView):
    """
        Тестовый view для проверки работы прилоежиня users
    """

    def get(self, request):
        data = {
            "message": "users app is working"
        }

        return Response(data=data, status=status.HTTP_200_OK)
