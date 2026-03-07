from base.base_service import BaseService, ServiceResult


class ItemListService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # заглушка
        return ServiceResult.success(
            {
                "message": "items list successfully shown",
            }
        )
