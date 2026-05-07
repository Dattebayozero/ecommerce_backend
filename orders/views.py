from django.db import transaction
from rest_framework import status, views, permissions, response
from cart.models import Cart
from .models import Order, OrderItem
from .serializers import OrderSerializer

class CheckoutView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        cart = Cart.objects.filter(user=request.user).first()
        
        if not cart or not cart.items.exists():
            return response.Response({"error": "Cart is empty"}, status=status.HTTP_400_BAD_REQUEST)

        with transaction.atomic():
            
            total_price = sum(item.quantity * item.product.price for item in cart.items.all())
            order = Order.objects.create(user=request.user, total_amount=total_price)

            
            for cart_item in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    product=cart_item.product,
                    quantity=cart_item.quantity,
                    price_at_purchase=cart_item.product.price
                )

            
            cart.items.all().delete()

        return response.Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)