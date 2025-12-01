from django.urls import path
from . import views

urlpatterns = [
    path('registro/', views.vista_registro_usuario, name='registro'),
    
    # Usamos las vistas basadas en clase para login/logout
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
]
