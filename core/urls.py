from django.urls import path
from . import views

urlpatterns = [
    # Ruta principal
    path('', views.vista_inicio, name='vista_inicio'),
    # Ruta acerca de (opcional)
    path('acerca/', views.vista_acerca_de, name='acerca'),
]
