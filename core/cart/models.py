from django.db import models
from django.contrib.auth.models import User

class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cart_items')
    product_id = models.IntegerField()
    title = models.CharField(max_length=255)
    price = models.FloatField()
    thumbnail = models.URLField()
    quantity = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product_id')

    def __str__(self):
        return f"{self.user.username} - {self.title}"


# ← new model
class Transaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transactions')
    reference = models.CharField(max_length=255, unique=True)
    amount = models.FloatField()
    status = models.CharField(max_length=50, default='success')
    date = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)  # ← for the notification badge

    def __str__(self):
        return f"{self.user.username} - {self.reference}"