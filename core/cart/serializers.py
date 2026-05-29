from rest_framework import serializers
from .models import CartItem, Transaction

class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = ['id', 'product_id', 'title', 'price', 'thumbnail', 'quantity']


class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ['id', 'reference', 'amount', 'status', 'date', 'is_read']