from django.urls import path
from . import views

urlpatterns = [
    # Ruta para registrar un nuevo cliente (público)
    path('registro/', views.registro_cliente, name='registro_cliente_nuevo'),

    # Rutas para el perfil del cliente (logueado)
    path('perfil/', views.perfil_usuario, name='perfil_usuario'),
    path('perfil/editar/', views.editar_perfil, name='editar_perfil'),
]