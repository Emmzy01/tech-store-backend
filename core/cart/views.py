from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import CartItem, Transaction
from .serializers import CartItemSerializer, TransactionSerializer

class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        items = CartItem.objects.filter(user=request.user)
        return Response(CartItemSerializer(items, many=True).data)

    def post(self, request):
        data = request.data
        item, created = CartItem.objects.get_or_create(
            user=request.user,
            product_id=data['product_id'],
            defaults={
                'title': data['title'],
                'price': data['price'],
                'thumbnail': data['thumbnail'],
                'quantity': 1,
            }
        )
        if not created:
            item.quantity += 1
            item.save()
        return Response(CartItemSerializer(item).data)


class CartItemView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        try:
            item = CartItem.objects.get(pk=pk, user=request.user)
            item.quantity = request.data.get('quantity', item.quantity)
            item.save()
            return Response(CartItemSerializer(item).data)
        except CartItem.DoesNotExist:
            return Response({'error': 'Item not found'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        try:
            item = CartItem.objects.get(pk=pk, user=request.user)
            item.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except CartItem.DoesNotExist:
            return Response({'error': 'Item not found'}, status=status.HTTP_404_NOT_FOUND)


# ← new views
class TransactionView(APIView):
    permission_classes = [IsAuthenticated]

    # get all transactions
    def get(self, request):
        transactions = Transaction.objects.filter(
            user=request.user
        ).order_by('-date')
        return Response(TransactionSerializer(transactions, many=True).data)

    # save a new transaction after payment
    def post(self, request):
        data = request.data
        transaction = Transaction.objects.create(
            user=request.user,
            reference=data['reference'],
            amount=data['amount'],
            status='success',
        )
        return Response(TransactionSerializer(transaction).data, status=status.HTTP_201_CREATED)


class UnreadTransactionsView(APIView):
    permission_classes = [IsAuthenticated]

    # get count of unread transactions for badge
    def get(self, request):
        count = Transaction.objects.filter(user=request.user, is_read=False).count()
        return Response({'unread': count})

    # mark all as read when user visits notifications page
    def post(self, request):
        Transaction.objects.filter(user=request.user, is_read=False).update(is_read=True)
        return Response({'message': 'Marked as read'})