from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("client", "coffee_obj", "size", "order", "price")
    search_fields = ("client", "coffee_obj", "order")