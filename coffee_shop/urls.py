from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('coffee_data/', include('coffee_data.urls')),
    path('orders/', include('orders.urls')),
]