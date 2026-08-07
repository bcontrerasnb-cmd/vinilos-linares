from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_lista_productos, name='lista_productos'),
    path('crear/', views.vista_crear_producto, name='crear_producto'),
    path('detalle/<int:pk>/', views.vista_detalle_producto, name='detalle_producto'),
    path('editar/<int:pk>/', views.vista_editar_producto, name='editar_producto'),
    path('eliminar/<int:pk>/', views.vista_eliminar_producto, name='eliminar_producto'),
    path('buscar/', views.vista_lista_productos, name='buscar_productos'),
]