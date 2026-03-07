from ..services import TransactionService
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAuthenticated


class TransactionView(BaseServiceView):
    """
    Обработка авторизации пользователя
    """
    service_class = TransactionService
    permission_classes = [IsAuthenticated]
