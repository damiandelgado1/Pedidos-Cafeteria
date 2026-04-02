from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("client", "coffee", "size", "orders", "price")
    search_fields = ("client", "coffee", "orders")