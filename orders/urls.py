from django.urls import path
from . import views

urlpatterns = [
    path('', views.view_order),
    path('create/', views.create_order),
    path('update/', views.update_order),
    path('delete/', views.delete_order),
]