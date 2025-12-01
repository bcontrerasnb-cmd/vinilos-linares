from django.urls import path
from . import views

urlpatterns = [
    # --- Ruta para la lista de productos ---
    path('', views.vista_lista_productos, name='lista_productos'),

    # --- Ruta para crear un producto  ---
    path('crear/', views.vista_crear_producto, name='crear_producto'),
    # 1. Ruta para editar un producto 
    path('<int:pk>/editar/', views.vista_editar_producto, name='editar_producto'),

    # Detalles de producto (vinilo)
    path('<int:pk>/', views.vista_detalle_producto, name='detalle_producto'),

    # 2. Ruta para eliminar un producto 
    path('<int:pk>/eliminar/', views.vista_eliminar_producto, name='eliminar_producto'),

    path('buscar/', views.buscar_productos, name='buscar_productos'),

    path('buscar/', views.buscar_productos, name='buscar_productos'),

    path('api/buscar/', views.buscar_productos_api, name='buscar_productos_api'),
]
