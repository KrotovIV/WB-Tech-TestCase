from base.base_service import BaseService, ServiceResult
from cart.services import CartListService, ClearCartService
from django.db import transaction
from items.models import Item
from ..models import Order, OrderItem


class OrderValidationService(BaseService):
    """Сервис для валидации заказа"""

    def check_items_quantity(self, cart_items, items_dict) -> ServiceResult:
        errors = []
        for cart_item in cart_items:
            item_id = cart_item['item']
            quantity = cart_item['quantity']

            item = items_dict.get(item_id)
            if not item:
                errors.append(f"Товар с ID {item_id} не найден")
                continue

            if item.stock_quantity < quantity:
                errors.append(
                    f"Товар '{item.name}' доступен в количестве {item.stock_quantity}, "
                    f"запрошено {quantity}"
                )
                continue

        if errors:
            return ServiceResult.failure(
                error="; ".join(errors),
                status_code=400
            )

        return ServiceResult.success()

    def execute_body(self, cart_items=None, user=None, **kwargs) -> ServiceResult:
        # Проверка на пустую корзину
        if not cart_items:
            return ServiceResult.failure(
                error="Корзина пуста",
                status_code=400
            )

        # Получаем все товары из корзины
        item_ids = [item['item'] for item in cart_items]
        items = Item.objects.filter(id__in=item_ids)
        items_dict = {item.id: item for item in items}

        # Проверка наличия товаров и остатков
        quantity_check_result = self.check_items_quantity(
            cart_items, items_dict)
        if not quantity_check_result.success:
            return quantity_check_result

        # Расчет общей суммы
        total_amount = sum(
            items_dict[item['item']].price * item['quantity']
            for item in cart_items
        )

        # Проверка баланса пользователя
        if float(user.balance) < float(total_amount):
            return ServiceResult.failure(
                error=f"Недостаточно средств. Баланс: {user.balance}, "
                f"сумма заказа: {total_amount}",
                status_code=400
            )

        return ServiceResult.success(data={
            'items_dict': items_dict,
            'total_amount': total_amount
        })


class RecordOrderService(BaseService):
    """Сервис для закрепления заказа и списания средств"""

    @transaction.atomic
    def execute_body(self, user=None, cart_items=None, items_dict=None,
                     total_amount=None, **kwargs) -> ServiceResult:

        # Списание баланса пользователя
        user.balance = float(user.balance) - float(total_amount)
        user.save()

        # Создание заказа
        order = Order.objects.create(
            user=user
        )

        # Создание позиций заказа и списание со склада
        order_items = []
        for cart_item in cart_items:
            item = items_dict[cart_item['item']]
            quantity = cart_item['quantity']

            # Списание со склада
            item.stock_quantity -= quantity
            item.save()

            # Создание позиции заказа
            OrderItem.objects.create(
                order=order,
                item=item,
                quantity=quantity,
                full_price=item.price * quantity
            )
            order_items.append({
                'item_name': item.name,
                'quantity': quantity,
                'price': float(item.price),
                'total': float(item.price * quantity)
            })

        return ServiceResult.success(data={
            'order': order,
            'order_items': order_items,
            'total_amount': float(total_amount),
            'new_balance': float(user.balance)
        })


class CreateOrderServcie(BaseService):
    """
    Создание заказа из корзины
    """

    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        # получение корзины
        cart_result = CartListService().execute(user=user)
        if not cart_result.success:
            return cart_result

        cart_items = cart_result.data['items']

        # валидация заказа
        validation_result = OrderValidationService().execute(
            cart_items=cart_items,
            user=user
        )
        if not validation_result.success:
            return validation_result

        # Создание заказа и списание средств
        creation_result = RecordOrderService().execute(
            user=user,
            cart_items=cart_items,
            items_dict=validation_result.data['items_dict'],
            total_amount=validation_result.data['total_amount']
        )
        if not creation_result.success:
            return creation_result

        # очистка корзины пользователя
        ClearCartService().execute(user=user)

        # Форматирование результата
        response_data = self._format_order_data(
            order=creation_result.data['order'],
            order_items=creation_result.data['order_items'],
            total_amount=creation_result.data['total_amount'],
            new_balance=creation_result.data['new_balance']
        )

        # возврат результата
        return ServiceResult.success(
            data=response_data
        )

    def _format_order_data(self, order, order_items, total_amount, new_balance):
        """Форматирование данных для ответа"""
        return {
            'order_id': order.id,
            'created_at': order.created_at,
            'total_amount': total_amount,
            'new_balance': new_balance,
            'items': [
                {
                    'item_name': item['item_name'],
                    'quantity': item['quantity'],
                    'price_per_item': item['price'],
                    'total_price': item['total']
                }
                for item in order_items
            ]
        }
