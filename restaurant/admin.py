from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Admin interface for Order model"""
    list_display = ('id', 'customer_name', 'food', 'quantity', 'created_at')
    list_filter = ('created_at', 'food')
    search_fields = ('customer_name', 'email', 'phone')
    readonly_fields = ('created_at',)
