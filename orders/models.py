from django.db import models
from coffee_data.models import Coffee

class Order(models.Model):
    client = models.CharField(max_length=25)
    coffee = models.ForeignKey(Coffee, on_delete=models.CASCADE, null=True)
    size = models.CharField(max_length=20)
    order = models.CharField(max_length=20)
    price = models.DecimalField(decimal_places=2, max_digits=10)

    def __str__(self):
        return f"Cliente: {self.client} | Cafe: {self.coffee} | Tamaño del Cafe: {self.size} | Precio Total: {self.price}"

    # Create new order of Coffee
    def create_order(id, client, coffee_obj, size, order, price):
        coffee_obj = Coffee.objects.get(pk=id)
        order_created = Order(client=client, coffee_id=coffee_obj, size=size, order=order, price=price)
        order_created.save()
        return f"Nueva orden creada:\n{order_created.coffee}\n{order_created.size}\n{order_created.order} para el Cliente {order_created.client}"

    # Show orders of the Client
    def show_orders(client):
        order_client = Order.objects.filter(client=client)
        return f"Orden del Cliente {order_client}"

    # Modify a Order of the Client
    def modify_order(type, coffee, id):
        order_update = Order.objects.get(pk=id)

        if order_update.coffee.type == coffee.type:
            return f"No tenemos ese Tipo de Cafe"

        else:
            order_update.coffee = coffee
            order_update.save()
            return f"Orden modificada"

    # Delete order of the Client
    def cancel_order(id):
        order_delete = Order.objects.get(pk=id)
        order_delete.delete()
        return f"Orden del Cliente {order_delete.client} cancelada"