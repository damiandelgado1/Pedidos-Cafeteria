from django.shortcuts import render
from .models import Coffee

# create new coffee product
def new_coffee(name, coffee_type, preparate):
    return Coffee.objects.create(
        name=name,
        type=coffee_type,
        preparate=preparate
    )

# view coffee availability
def view_coffee(coffee_type):
    return Coffee.objects.filter(type=coffee_type)

# update exists coffee product
def update_coffee(coffee_id, new_type):
    update_product = Coffee.objects.get(id=coffee_id)

    update_product.type = new_type
    update_product.save()
    return update_product

# delete coffee product
def delete_coffee():
    delete_product = Coffee.objects.get(id=1)
    delete_product.delete()