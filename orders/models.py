from django.db import models

class NewOrder(models.Model):
    client_name = models.CharField(max_length=25)
    coffee = models.ForeignKey(to="coffee_data.Coffee", on_delete=models.CASCADE, null=True)
    coffee_size = models.CharField(max_length=20)
    order_type = models.CharField(max_length=20)
    price_total = models.DecimalField(decimal_places=2, max_digits=10)

    def __str__(self):
        return f"Cliente: {self.client_name} | Cafe: {self.coffee} | Tamaño del Cafe: {self.coffee_size} | Tipo de Orden: {self.order_type} | Precio Total: {self.price_total}"