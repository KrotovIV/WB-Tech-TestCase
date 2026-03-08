from rest_framework import serializers
from drf_spectacular.types import OpenApiTypes
from typing import List, Union, Tuple, Dict, Type
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiResponse
from typing import List, Union


def doc_description(description: str):
    """
    Декоратор для добавления описания к эндпоинту в Swagger документации.

    Args:
        description: Текст описания для эндпоинта
    """
    def decorator(view_func):
        # Если view уже обернута в extend_schema, дополняем существующую схему
        if hasattr(view_func, 'extend_schema_data'):
            view_func.extend_schema_data['description'] = description
        else:
            # Создаем новую extend_schema обертку
            view_func = extend_schema(
                description=description
            )(view_func)
        return view_func
    return decorator


def doc_parameters(
    parameters: List[Tuple[str, Union[type, OpenApiTypes], str, bool]] = None,
    **additional_params
):
    """
    Декоратор для добавления описания параметров эндпоинта.

    Args:
        parameters: Список кортежей (имя_параметра, тип, описание, обязательный)
                   Тип может быть Python типом (str, int, float, bool) или OpenApiTypes
        **additional_params: Дополнительные параметры для extend_schema

    Пример:
        @doc_parameters([
            ('category_id', int, 'ID категории для фильтрации', True),
            ('search', str, 'Поисковый запрос', False),
            ('price_min', float, 'Минимальная цена', False)
        ])
    """
    def decorator(view_func):
        openapi_params = []

        if parameters:
            for param in parameters:
                name, param_type, description, required = param

                # Конвертируем Python типы в OpenApiTypes
                if param_type == str:
                    openapi_type = OpenApiTypes.STR
                elif param_type == int:
                    openapi_type = OpenApiTypes.INT
                elif param_type == float:
                    openapi_type = OpenApiTypes.FLOAT
                elif param_type == bool:
                    openapi_type = OpenApiTypes.BOOL
                else:
                    openapi_type = param_type

                openapi_params.append(
                    OpenApiParameter(
                        name=name,
                        type=openapi_type,
                        description=description,
                        required=required,
                        location=OpenApiParameter.QUERY  # По умолчанию query параметры
                    )
                )

        # Подготавливаем kwargs для extend_schema
        extend_kwargs = {'parameters': openapi_params}
        extend_kwargs.update(additional_params)

        # Проверяем, есть ли уже extend_schema данные
        if hasattr(view_func, 'extend_schema_data'):
            existing_params = view_func.extend_schema_data.get(
                'parameters', [])
            view_func.extend_schema_data['parameters'] = existing_params + \
                openapi_params
            view_func.extend_schema_data.update(additional_params)
            return view_func
        else:
            return extend_schema(**extend_kwargs)(view_func)

    return decorator


def doc_response(
    response_data: Dict[str, Union[type, OpenApiTypes,
                                   Type[serializers.Serializer]]] = None,
    status_code: int = 200,
    description: str = "Успешный ответ"
):
    """
    Декоратор для добавления описания ответа эндпоинта.

    Args:
        response_data: Словарь с описанием полей ответа
                      { 'имя_поля': тип }
        status_code: HTTP статус код ответа
        description: Описание ответа

    Пример:
        @doc_response({
            'id': int,
            'name': str
        })
    """
    def decorator(view_func):
        if response_data:
            # Создаем динамический сериализатор для ответа
            attrs = {
                '__module__': 'base.document_decorators',
                # Предотвращаем конфликты имен
                'Meta': type('Meta', (), {'ref_name': None})
            }

            for field_name, (field_type) in response_data.items():
                if field_type == int:
                    field_class = serializers.IntegerField
                elif field_type == str:
                    field_class = serializers.CharField
                elif field_type == float:
                    field_class = serializers.FloatField
                elif field_type == bool:
                    field_class = serializers.BooleanField
                elif hasattr(field_type, '__bases__') and serializers.Serializer in field_type.__bases__:
                    attrs[field_name] = field_type()
                    continue
                else:
                    field_class = serializers.CharField  # По умолчанию

                attrs[field_name] = field_class()

            ResponseSerializer = type(
                'DynamicResponseSerializer', (serializers.Serializer,), attrs)

            extend_kwargs = {
                'responses': {
                    status_code: OpenApiResponse(
                        response=ResponseSerializer,
                        description=description
                    )
                }
            }
        else:
            extend_kwargs = {}

        if hasattr(view_func, 'extend_schema_data'):
            view_func.extend_schema_data.update(extend_kwargs)
            return view_func
        else:
            return extend_schema(**extend_kwargs)(view_func)

    return decorator
