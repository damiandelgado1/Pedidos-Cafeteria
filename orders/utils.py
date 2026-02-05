from django.shortcuts import render
from .models import NewOrder

# create new order
def create_order(client, coffee, size, order, total):
    return NewOrder.objects.create(
        client = client,
        coffee_new = coffee,
        size = size,
        order = order,
        total_payment = total
    )

# Mostrar pedidos actuales
def view_order():
    return NewOrder.objects.all()

# update exits order
def update_order(order_id, new_status):
    order_change = NewOrder.objects.get(id=order_id)
    order_change = new_status
    order_change.save()
    return order_change

# delete exists order
def delete_order():
    order_delete = NewOrder.objects.get(id=1)
    order_delete.delete(client='client_name')