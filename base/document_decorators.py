from rest_framework import serializers
from drf_spectacular.types import OpenApiTypes
from typing import List, Union, Tuple, Dict, Type
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiResponse
from typing import List, Union


def doc_response(
    response_data: Dict[str, Union[type, OpenApiTypes,
                                   Type[serializers.Serializer], list, dict]] = None,
    status_code: int = 200,
    description: str = "Успешный ответ"
):
    """
    Декоратор для добавления описания ответа эндпоинта.
    """
    def create_serializer_from_dict(data_dict: Dict, serializer_name: str = 'DynamicSerializer'):
        """Рекурсивно создает сериализатор из словаря"""
        attrs = {
            '__module__': 'base.document_decorators',
            'Meta': type('Meta', (), {'ref_name': None})
        }

        for field_name, field_value in data_dict.items():
            if isinstance(field_value, dict):
                nested_serializer = create_serializer_from_dict(
                    field_value,
                    f'{serializer_name}_{field_name}'
                )
                attrs[field_name] = nested_serializer()
            elif isinstance(field_value, list) and len(field_value) > 0:
                list_item = field_value[0]
                if isinstance(list_item, dict):
                    item_serializer = create_serializer_from_dict(
                        list_item,
                        f'{serializer_name}_{field_name}_item'
                    )
                    attrs[field_name] = serializers.ListField(
                        child=item_serializer()
                    )
                else:
                    field_class = get_field_class(list_item)
                    attrs[field_name] = serializers.ListField(
                        child=field_class()
                    )
            else:
                field_class = get_field_class(field_value)
                attrs[field_name] = field_class()

        return type(serializer_name, (serializers.Serializer,), attrs)

    def get_field_class(field_type):
        """Определяет класс поля по типу"""
        if field_type == int:
            return serializers.IntegerField
        elif field_type == str:
            return serializers.CharField
        elif field_type == float:
            return serializers.FloatField
        elif field_type == bool:
            return serializers.BooleanField
        elif hasattr(field_type, '__bases__') and serializers.Serializer in field_type.__bases__:
            return field_type
        else:
            return serializers.CharField

    def decorator(view_func):
        if response_data:
            # Создаем уникальное имя для каждого сериализатора
            import uuid
            unique_id = str(uuid.uuid4())[:8]
            ResponseSerializer = create_serializer_from_dict(
                response_data,
                f'DynamicResponseSerializer_{unique_id}'
            )

            # Создаем новые extend_kwargs, а не используем существующие
            extend_kwargs = {
                'responses': {
                    status_code: OpenApiResponse(
                        response=ResponseSerializer,
                        description=description
                    )
                }
            }

            # Применяем extend_schema напрямую, без проверки существующих данных
            return extend_schema(**extend_kwargs)(view_func)
        else:
            return view_func

    return decorator


def doc_parameters(
    parameters: List[Tuple[str, Union[type, OpenApiTypes], str, bool]] = None,
    **additional_params
):
    """
    Декоратор для добавления описания параметров эндпоинта.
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
                        location=OpenApiParameter.QUERY
                    )
                )

        # Подготавливаем kwargs для extend_schema
        extend_kwargs = {'parameters': openapi_params}
        extend_kwargs.update(additional_params)

        # Всегда применяем новый extend_schema, не накапливаем данные
        return extend_schema(**extend_kwargs)(view_func)

    return decorator


def doc_description(description: str):
    """
    Декоратор для добавления описания к эндпоинту в Swagger документации.
    """
    def decorator(view_func):
        # Всегда создаем новый extend_schema с описанием
        return extend_schema(description=description)(view_func)
    return decorator
