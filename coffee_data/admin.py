from django.contrib import admin
from .models import Coffee

@admin.register(Coffee)
class CoffeeAdmin(admin.ModelAdmin):
    list_display = ("coffee_name", "coffee_type", "preparation_type")
    search_fields = ("coffee_name", "coffee_type")