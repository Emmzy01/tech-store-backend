from django.urls import path
from .views import CartView, CartItemView, TransactionView, UnreadTransactionsView

urlpatterns = [
    path('', CartView.as_view(), name='cart'),
    path('<int:pk>/', CartItemView.as_view(), name='cart-item'),
    path('transactions/', TransactionView.as_view(), name='transactions'),
    path('transactions/unread/', UnreadTransactionsView.as_view(), name='unread-transactions'),
]