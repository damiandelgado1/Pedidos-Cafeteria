from django.shortcuts import render
from .models import NewOrder

# create new order
def create_order():
    order_new = NewOrder.objects.create(
        client = 'client_name',
        coffee_new = 'coffee',
        size = 'coffee_size',
        order = 'order_type',
        total_payment = 'price_total'
    )

    order_new.save()

    return f"Nueva Orden: {order_new}"

# Mostrar pedidos actuales


# update exits order


# delete exists order