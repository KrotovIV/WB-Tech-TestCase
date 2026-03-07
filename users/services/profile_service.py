from base.base_service import BaseService, ServiceResult


class UserProfileService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:

        data = {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "balance": str(user.balance)
        }

        return ServiceResult.success(data)
