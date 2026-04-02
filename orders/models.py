from django.db import models
from coffee_data.models import Coffee

class Order(models.Model):
    client = models.CharField(max_length=25)
    coffee_obj = models.ForeignKey(Coffee, on_delete=models.CASCADE, null=True)
    size = models.CharField(max_length=20)
    order = models.IntegerField()
    price = models.DecimalField(decimal_places=2, max_digits=10)

    def __str__(self):
        print(f"Cliente: {self.client} | Cafe: {self.coffee_obj} | Tamaño del Cafe: {self.size} | Precio Total: {self.price}")

    # Create new order of Coffee
    def create_order(id, client, coffee_obj, size, order, price):
        coffee_obj = Coffee.objects.get(pk=id)
        order_created = Order.objects.create(client=client, coffee_obj=coffee_obj, size=size, order=order, price=price)
        order_created.save()
        print(f"Nueva orden creada:\n{order_created.coffee_obj}\n{order_created.size}\n{order_created.order} para el Cliente {order_created.client}")

    # Show orders of the Client
    def show_orders(client):
        order_client = Order.objects.filter(client=client)
        print(f"Orden del Cliente {order_client}")

    # Modify a Order of the Client
    def modify_order(type, coffee_obj, id):
        order_update = Order.objects.get(pk=id)

        if order_update.coffee_obj.type == coffee_obj.type:
            print(f"No tenemos ese Tipo de Cafe")

        else:
            order_update.coffee_obj = coffee_obj
            order_update.save()
            print(f"Orden modificada")

    # Delete order of the Client
    def cancel_order(id):
        order_delete = Order.objects.get(pk=id)
        order_delete.delete()
        print(f"Orden del Cliente {order_delete.client} cancelada")