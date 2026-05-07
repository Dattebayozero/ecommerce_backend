from rest_framework import generics, permissions
from .models import Cart, CartItem
from .serializers import CartItemSerializer, CartSerializer

class AddToCartView(generics.CreateAPIView):
    serializer_class = CartItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        serializer.save(cart=cart)

class CartView(generics.RetrieveAPIView):
    serializer_class = CartSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        

from rest_framework import generics, permissions
from .models import CartItem
from .serializers import CartItemSerializer



class CartItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    
    def get_queryset(self):
        return CartItem.objects.filter(cart__user=self.request.user)