from django.urls import path
from . import views

urlpatterns = [
    path('', views.ver_carrito, name='ver_carrito'),
    path('agregar/<int:producto_id>/', views.agregar_producto, name='agregar_al_carrito'),
    path('eliminar/<int:item_id>/', views.eliminar_producto, name='eliminar_del_carrito'),
    path('restar/<int:item_id>/', views.restar_producto, name='restar_del_carrito'),
]