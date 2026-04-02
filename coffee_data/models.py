from django.db import models

class Coffee(models.Model):
    name = models.CharField(max_length=20)
    type = models.CharField(max_length=20)
    preparation = models.CharField(max_length=20)

    def __str__(self):
        return f"Cafe: {self.name} | Tipo: {self.type} | Preparado: {self.preparation}"

    # View coffee's in the Shop for Name or Type
    def show_coffee(self, name):
        coffee_view = Coffee.objects.all()
        coffee_filter = Coffee.objects.filter(name=name)
        
        return coffee_view, coffee_filter

    # Create new coffee for Sales
    def new_coffee(self, name, type, preparation):
        coffee = Coffee.objects.create(name=name, type=type, preparation=preparation)

        coffee.save()
        return f"Cafe creado: {coffee}"

    # Delete Coffee by the Shop
    def delete_coffee(self, id):
        coffee_delete = Coffee.objects.get(pk=id)
        coffee_delete.delete()
        return f"Cafe eliminado {coffee_delete}"