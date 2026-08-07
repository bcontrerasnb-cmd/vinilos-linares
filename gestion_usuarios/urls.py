# gestion_usuarios/urls.py
from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    # Ruta para iniciar sesión
    path('login/', views.CustomLoginView.as_view(), name='login'),

    # Ruta para cerrar sesión (redirige al inicio por defecto)
    path('logout/', LogoutView.as_view(next_page='vista_inicio'), name='logout'),

    # Ruta para registrarse (la que causaba el error)
    path('registro/', views.registro_cliente, name='registro_cliente'),
]