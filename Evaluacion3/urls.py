from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Tus aplicaciones existentes
    path('', include('core.urls')),                     # Aquí debería estar tu url 'inicio'
    path('productos/', include('gestion_productos.urls')),
    path('usuarios/', include('gestion_usuarios.urls')),

    # La nueva aplicación para los clientes
    path('clientes/', include('registro_clientes.urls')),
    path('carrito/', include('carrito.urls')),
]

# Configuración para servir archivos multimedia (imágenes de vinilos) en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

