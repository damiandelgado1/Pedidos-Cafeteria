from django.contrib import admin
from .models import NewOrder

@admin.register(NewOrder)
class CoffeeAdmin(admin.ModelAdmin):
    list_display = ("client_name", "coffee", "coffee_size", "order_type", "price_total")
    search_fields = ("client_name", "coffee", "order_type")