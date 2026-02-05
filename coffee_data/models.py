from django.db import models

class Coffee(models.Model):
    coffee_name = models.CharField(max_length=20)
    coffee_type = models.CharField(max_length=20)
    preparation_type = models.CharField(max_length=20)

    def __str__(self):
        return f"Cafe: {self.coffee_name} | Tipo: {self.coffee_type} | Tipo de Preparado: {self.preparation_type}"