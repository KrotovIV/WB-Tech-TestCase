from .base import BaseService, ServiceResult


class UserRegistrationService(BaseService):
    def execute(self, *args, **kwarts) -> ServiceResult:
        # заглушка
        return ServiceResult.success(
            {
                "message": "registration service is ready",
            },
            status_code=201
        )
