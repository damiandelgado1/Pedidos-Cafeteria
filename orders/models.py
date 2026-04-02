from django.db import models
from coffee_data.models import Coffee

class Order(models.Model):
    client = models.CharField(max_length=25)
    coffee = models.ForeignKey(Coffee, on_delete=models.CASCADE, null=True)
    size = models.CharField(max_length=20)
    orders = models.IntegerField()
    price = models.DecimalField(decimal_places=2, max_digits=10)

    def __str__(self):
        return f"Cliente: {self.client} | Cafe: {self.coffee} | Tamaño del Cafe: {self.size} | Precio Total: {self.price}"

    # Create new order of Coffee
    @classmethod
    def create_order(cls, client, name_coffee, size, orders, price):
        coffee = Coffee.objects.get(name=name_coffee)

        order_created = Order.objects.create(client=client, coffee=coffee, size=size, orders=orders, price=price)

        return order_created

    # Show orders of the Client
    @classmethod
    def show_orders(cls, client):
        order_client = Order.objects.filter(client=client)
        return f"Orden del Cliente {order_client}"

    # Modify a Order of the Client
    @classmethod
    def modify_order(cls, coffee_obj, id):
        order_update = Order.objects.get(pk=id)

        if order_update.coffee.type == coffee_obj.type:
            return f"No tenemos ese Tipo de Cafe"

        else:
            order_update.coffee = coffee_obj
            order_update.save()
            return f"Orden modificada"

    # Delete order of the Client
    @classmethod
    def cancel_order(cls, id):
        order_delete = Order.objects.get(pk=id)
        order_delete.delete()
        return f"Orden del Cliente {order_delete.client} cancelada"