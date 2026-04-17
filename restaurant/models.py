from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone
from core.models import Food


class Order(models.Model):
    """Order model for customer orders"""
    customer_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    food = models.ForeignKey(Food, on_delete=models.PROTECT, related_name='orders')
    quantity = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)]
    )
    note = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Order #{self.id} - {self.customer_name}"

    @property
    def total_price(self):
        """Calculate total price for the order"""
        return self.food.price * self.quantity
