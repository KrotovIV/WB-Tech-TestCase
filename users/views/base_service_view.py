from rest_framework.views import APIView
from rest_framework.response import Response
from ..services import BaseService
from typing import List, Any


class BaseServiceView(APIView):
    """
    Базовый класс для view сервисов
    """

    service_class: BaseService = None  # должен быть переопределен в наследниках
    permission_classes: List[Any] = []
    allowed_methods: List[str] = ['post']  # по умолчанию только post

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if not self.service_class:
            raise NotImplementedError(
                "service_class must be overrided"
            )
        self.service = self.service_class()

    def dispatch(self, request, *args, **kwargs):
        """
        Проверка разрешен ли http метод
        Нужен потому что в базовом классе определены и get и post
        """
        if request.method.lower() not in [m.lower() for m in self.allowed_methods]:
            return self.http_method_not_allowed(request, *args, **kwargs)
        return super().dispatch(request, *args, **kwargs)

    def execute_service(self, data=None, user=None):
        """Общий метод для выполнения сервиса"""
        if data:
            result = self.service.execute(data)
        else:
            result = self.service.execute(user)

        return Response(
            data=result.to_response(),
            status=result.status_code
        )

    def post(self, request):
        """Обработка POST-запросов"""
        return self.execute_service(data=request.data)

    def get(self, request):
        """Обработка GET-запросов"""
        return self.execute_service(user=request.user)
