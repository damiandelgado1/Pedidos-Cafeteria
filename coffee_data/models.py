from django.db import models

class Coffee(models.Model):
    name = models.CharField(max_length=20)
    type = models.CharField(max_length=20)
    preparation = models.CharField(max_length=20)

    def __str__(self):
        return f"Cafe: {self.name} | Tipo: {self.type} | Tipo de Preparado: {self.preparation}"

    # View coffee's in the Shop for Name or Type
    def show_coffee(self, coffee):
        self.coffee_view = Coffee.objects.all()

        self.coffee_filter = Coffee.objects.filter(name=coffee)
        return f"Tipo de Cafe {self.coffee_filter}"

    # Create new coffee for Sales
    def new_coffee(self, name, type, preparation):
        self.coffee = Coffee(name=name, type=type, preparation=preparation)
        self.coffee.save()
        return f"Cafe creado: {self.coffee}"

    # Delete Coffee by the Shop
    def delete_coffee(self, id):
        self.coffee_delete = Coffee.objects.get(pk=id)
        self.coffee_delete.delete()
        return f"Cafe eliminado {self.coffee_delete}"