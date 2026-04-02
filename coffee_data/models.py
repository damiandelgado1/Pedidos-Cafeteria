from django.db import models

class Coffee(models.Model):
    name = models.CharField(max_length=20)
    type = models.CharField(max_length=20)
    preparation = models.CharField(max_length=20)

    def __str__(self):
        print(f"Cafe: {self.name} | Tipo: {self.type} | Tipo de Preparado: {self.preparation}")

    # View coffee's in the Shop for Name or Type
    def show_coffee(coffee):
        coffee_view = Coffee.objects.all()
        print(f"Cafe's disponibles {coffee_view}")

        coffee_filter = Coffee.objects.filter(name=coffee)
        print(f"Tipo de Cafe {coffee_filter}")

    # Create new coffee for Sales
    def new_coffee(name, type, preparation):
        coffee = Coffee.objects.create(
            name=name,
            type=type,
            preparation=preparation
        )

        coffee.save()
        print(f"Cafe creado: {coffee}")

    # Delete Coffee by the Shop
    def delete_coffee(id):
        coffee_delete = Coffee.objects.get(pk=id)
        coffee_delete.delete()
        print(f"Cafe eliminado {coffee_delete}")