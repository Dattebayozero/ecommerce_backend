from django.urls import path
from .views import AddToCartView, CartView, CartItemDetailView

urlpatterns = [
    path('', CartView.as_view(), name='cart-view'),
    path('add/', AddToCartView.as_view(), name='add-to-cart'),
    path('', CartView.as_view(), name='cart-detail'), 
    path('item/<int:pk>/', CartItemDetailView.as_view(), name='cart-item-detail'), 
]