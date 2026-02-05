from django.urls import path
from . import views

urlpatterns = [
    path('', views.view_coffee),
    path('create/', views.new_coffee),
    path('update/', views.update_coffee),
    path('delete/', views.delete_coffee),
]