
from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_vehicle, name='add_vehicle'),
    path('list/', views.vehicle_list, name='vehicle_list'),
    
    path(
        'edit/<int:vehicle_id>/',
        views.edit_vehicle,
        name='edit_vehicle'
    ),
    path(
        'delete/<int:vehicle_id>/',
         views.delete_vehicle,
         name='delete_vehicle'
         ),
]
