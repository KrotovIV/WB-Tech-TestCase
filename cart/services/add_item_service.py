import logging
from base.base_service import BaseService, ServiceResult
from ..serializers import AddItemSerializer
from ..models import CartItem, Item

logger = logging.getLogger(__name__)


class AddItemService(BaseService):
    def execute_body(self, data=None, user=None, **kwargs) -> ServiceResult:
        logger.info(
            f"Attempting to add item to cart for user: {user.id if user else 'Unknown'}")

        # валидация
        serializer = AddItemSerializer(data=data)
        if not serializer.is_valid():
            logger.warning(
                f"Item addition failed validation for user {user.id if user else 'Unknown'}: {serializer.errors}")
            return ServiceResult.failure(
                error=serializer.errors
            )

        cart = user.cart

        item_id = serializer.validated_data['id']
        amount = serializer.validated_data['amount']

        logger.debug(
            f"User {user.id} attempting to add item {item_id} with amount {amount}")

        try:
            item = Item.objects.get(id=item_id)
        except Item.DoesNotExist:
            logger.error(
                f"Item not found with id: {item_id} for user {user.id}")
            return ServiceResult.failure(error="Item not found")

        # проверка на наличие в корзине
        if self.item_already_exists(cart, item):
            logger.warning(
                f"Item '{item.name}' (ID: {item_id}) is already in cart for user {user.id}")
            return ServiceResult.failure(
                error=f"Item '{item.name}' is already in your cart. Please update quantity instead.",
            )

        CartItem.objects.create(
            cart=cart,
            item=item,
            quantity=amount
        )

        logger.info(
            f"Successfully added item '{item.name}' (ID: {item_id}) to cart for user {user.id}")

        return ServiceResult.success(
            data={
                "message": "item added to cart successfully",
            },
        )

    def item_already_exists(self, cart, item):
        logger.debug(
            f"Checking if item {item.id} already exists in cart {cart.id}")
        return CartItem.objects.filter(
            cart=cart,
            item=item
        ).first()
