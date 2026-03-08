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
                                   Type[serializers.Serializer], list, dict]] = None,
    status_code: int = 200,
    description: str = "Успешный ответ"
):
    """
    Декоратор для добавления описания ответа эндпоинта.

    Args:
        response_data: Словарь с описанием полей ответа
                      { 'имя_поля': тип или структура }
        status_code: HTTP статус код ответа
        description: Описание ответа

    Пример:
        @doc_response({
            'items': [{'cart': int, 'item': int, 'quantity': int}]
        })
    """
    def create_serializer_from_dict(data_dict: Dict, serializer_name: str = 'DynamicSerializer'):
        """Рекурсивно создает сериализатор из словаря"""
        attrs = {
            '__module__': 'base.document_decorators',
            'Meta': type('Meta', (), {'ref_name': None})
        }

        for field_name, field_value in data_dict.items():
            if isinstance(field_value, dict):
                # Если значение - словарь, создаем вложенный сериализатор
                nested_serializer = create_serializer_from_dict(
                    field_value,
                    f'{serializer_name}_{field_name}'
                )
                attrs[field_name] = nested_serializer()
            elif isinstance(field_value, list) and len(field_value) > 0:
                # Если значение - список, обрабатываем как список
                list_item = field_value[0]
                if isinstance(list_item, dict):
                    # Создаем сериализатор для элементов списка
                    item_serializer = create_serializer_from_dict(
                        list_item,
                        f'{serializer_name}_{field_name}_item'
                    )
                    attrs[field_name] = serializers.ListField(
                        child=item_serializer()
                    )
                else:
                    # Простой список (строки, числа и т.д.)
                    field_class = get_field_class(list_item)
                    attrs[field_name] = serializers.ListField(
                        child=field_class()
                    )
            else:
                # Простое поле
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
            # Создаем динамический сериализатор для ответа
            ResponseSerializer = create_serializer_from_dict(
                response_data,
                'DynamicResponseSerializer'
            )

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
