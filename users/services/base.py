from abc import ABC, abstractmethod
from typing import Any, Dict


class ServiceResult:
    """
    Класс для представления результата работы сервиса
    """

    def __init__(self, success: bool, data: Any = None, error: str = None, status_code: int = None):
        self.success = success
        self.data = data
        self.error = error
        self.status_code = status_code or (200 if self.success else 400)

    @classmethod
    def success(cls, data: Any = None, status_code: int = 200):
        return cls(success=True, data=data, status_code=status_code)

    @classmethod
    def failure(cls, error: str = None, status_code: int = 400):
        return cls(success=False, error=error, status_code=status_code)

    def to_response(self) -> Dict:
        if self.success:
            return {
                "status": "success",
                "data": self.data
            }

        return {
            "status": "error",
            "message": self.error
        }


class BaseService(ABC):
    """
    Абстрактный базовый класс для сервисов
    """

    def execute(self, data=None, user=None, **kwargs) -> ServiceResult:
        """
            Обработка ошибок и вызов execute_body()
        """
        try:
            result = self.execute_body(data=data, user=user, **kwargs)
            return result
        except Exception as e:
            return ServiceResult.failure(
                error=str(e)
            )

    @abstractmethod
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        """Метод для выполнения бизнес-логики"""
        pass
