from django.shortcuts import render
from .models import Coffee

# create new coffee product
def new_coffee():
    new_product = Coffee.objects.create(
        name = 'coffee_name',
        type = 'coffee_type',
        preparate = 'preparation_type'
    )

    new_product.save()

    return f"Nuevo cafe: {new_product}"

# update exists coffee product


# delete coffee product