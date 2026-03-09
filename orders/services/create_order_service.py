import logging
from base.base_service import BaseService, ServiceResult
from cart.services import CartListService, ClearCartService
from django.db import transaction
from items.models import Item
from ..models import Order, OrderItem

logger = logging.getLogger(__name__)


class OrderValidationService(BaseService):
    """Сервис для валидации заказа"""

    def check_items_quantity(self, cart_items, items_dict) -> ServiceResult:
        errors = []
        for cart_item in cart_items:
            item_id = cart_item['item']
            quantity = cart_item['quantity']

            item = items_dict.get(item_id)
            if not item:
                error_msg = f"Товар с ID {item_id} не найден"
                logger.warning(f"Order validation failed: {error_msg}")
                errors.append(error_msg)
                continue

            if item.stock_quantity < quantity:
                error_msg = (
                    f"Товар '{item.name}' доступен в количестве {item.stock_quantity}, "
                    f"запрошено {quantity}"
                )
                logger.warning(f"Insufficient stock: {error_msg}")
                errors.append(error_msg)
                continue

        if errors:
            error_message = "; ".join(errors)
            logger.warning(f"Order validation failed: {error_message}")
            return ServiceResult.failure(
                error=error_message,
                status_code=400
            )

        logger.debug("All items quantity check passed")
        return ServiceResult.success()

    def execute_body(self, cart_items=None, user=None, **kwargs) -> ServiceResult:
        logger.info(f"Starting order validation for user {user.id}")

        # Проверка на пустую корзину
        if not cart_items:
            logger.warning(
                f"Order validation failed: Cart is empty for user {user.id}")
            return ServiceResult.failure(
                error="Корзина пуста",
                status_code=400
            )

        logger.debug(f"User {user.id} cart contains {len(cart_items)} items")

        # Получаем все товары из корзины
        item_ids = [item['item'] for item in cart_items]
        items = Item.objects.filter(id__in=item_ids)
        items_dict = {item.id: item for item in items}

        # Проверка наличия всех товаров
        found_ids = set(items_dict.keys())
        requested_ids = set(item_ids)
        missing_ids = requested_ids - found_ids
        if missing_ids:
            logger.warning(
                f"Items not found for user {user.id}: {missing_ids}")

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
        logger.debug(
            f"Calculated total amount for user {user.id}: {total_amount}")

        # Проверка баланса пользователя
        if float(user.balance) < float(total_amount):
            logger.warning(
                f"Insufficient balance for user {user.id}. "
                f"Balance: {user.balance}, required: {total_amount}"
            )
            return ServiceResult.failure(
                error=f"Недостаточно средств. Баланс: {user.balance}, "
                f"сумма заказа: {total_amount}",
                status_code=400
            )

        logger.info(f"Order validation successful for user {user.id}")
        return ServiceResult.success(data={
            'items_dict': items_dict,
            'total_amount': total_amount
        })


class RecordOrderService(BaseService):
    """Сервис для закрепления заказа и списания средств"""

    @transaction.atomic
    def execute_body(self, user=None, cart_items=None, items_dict=None,
                     total_amount=None, **kwargs) -> ServiceResult:

        logger.info(f"Starting order recording for user {user.id}")
        logger.debug(
            f"Order details - Total amount: {total_amount}, Items: {len(cart_items)}")

        # Списание баланса пользователя
        old_balance = float(user.balance)
        new_balance = old_balance - float(total_amount)
        user.balance = new_balance
        user.save()
        logger.debug(
            f"User {user.id} balance updated: {old_balance} -> {new_balance}")

        # Создание заказа
        order = Order.objects.create(
            user=user
        )
        logger.info(f"Order {order.id} created for user {user.id}")

        # Создание позиций заказа и списание со склада
        order_items = []
        for cart_item in cart_items:
            item = items_dict[cart_item['item']]
            quantity = cart_item['quantity']
            old_stock = item.stock_quantity

            # Списание со склада
            item.stock_quantity -= quantity
            item.save()
            logger.debug(
                f"Item {item.id} stock updated: {old_stock} -> {item.stock_quantity}")

            # Создание позиции заказа
            total_price = item.price * quantity
            OrderItem.objects.create(
                order=order,
                item=item,
                quantity=quantity,
                full_price=total_price
            )
            order_items.append({
                'item_name': item.name,
                'quantity': quantity,
                'price': float(item.price),
                'total': float(total_price)
            })
            logger.debug(
                f"Order item created for item {item.id} (quantity: {quantity}, price: {total_price})")

        logger.info(
            f"Order {order.id} successfully recorded with {len(order_items)} items")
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
        logger.info(f"Starting order creation process for user {user.id}")

        # получение корзины
        logger.debug(f"Fetching cart for user {user.id}")
        cart_result = CartListService().execute(user=user)
        if not cart_result.success:
            logger.warning(
                f"Failed to fetch cart for user {user.id}: {cart_result.error}")
            return cart_result

        cart_items = cart_result.data['items']
        logger.debug(
            f"Retrieved {len(cart_items)} items from cart for user {user.id}")

        # валидация заказа
        logger.debug(f"Validating order for user {user.id}")
        validation_result = OrderValidationService().execute(
            cart_items=cart_items,
            user=user
        )
        if not validation_result.success:
            logger.warning(
                f"Order validation failed for user {user.id}: {validation_result.error}")
            return validation_result

        # Создание заказа и списание средств
        logger.debug(f"Recording order for user {user.id}")
        creation_result = RecordOrderService().execute(
            user=user,
            cart_items=cart_items,
            items_dict=validation_result.data['items_dict'],
            total_amount=validation_result.data['total_amount']
        )
        if not creation_result.success:
            logger.error(
                f"Order recording failed for user {user.id}: {creation_result.error}")
            return creation_result

        # очистка корзины пользователя
        logger.debug(f"Clearing cart for user {user.id}")
        ClearCartService().execute(user=user)

        # Форматирование результата
        response_data = self._format_order_data(
            order=creation_result.data['order'],
            order_items=creation_result.data['order_items'],
            total_amount=creation_result.data['total_amount'],
            new_balance=creation_result.data['new_balance']
        )

        logger.info(
            f"Order {creation_result.data['order'].id} successfully created for user {user.id}")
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
