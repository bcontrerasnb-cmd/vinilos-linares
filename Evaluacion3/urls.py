"""
URL configuration for Evaluacion3 project.
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import RedirectView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),


    path('inicio/', include('core.urls')),
    path('usuarios/', include('gestion_usuarios.urls')), # <-- Define 'login'
    path('productos/', include('gestion_productos.urls')),
    path('clientes/', include('registro_clientes.urls')),
    path('carrito/', include('carrito.urls')),
    path('pedidos/', include('pedidos.urls')),

   
    #    Ahora que Django ya cargó 'gestion_usuarios.urls', 
    #    ya sabe qué es 'login'.
    path('', RedirectView.as_view(pattern_name='inicio'), name='inicio-redirect'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

