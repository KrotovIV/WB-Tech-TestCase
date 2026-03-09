from ..services import TransactionService
from base.base_service_view import BaseServiceView
from rest_framework.permissions import IsAuthenticated
from base.document_decorators import *


@doc_description('Пополнение баланса пользователя')
@doc_parameters([
    ('amount', float, 'сумма', True)
])
@doc_response({
    "message": str,
    "balance": float
})
class TransactionView(BaseServiceView):
    service_class = TransactionService
    permission_classes = [IsAuthenticated]
