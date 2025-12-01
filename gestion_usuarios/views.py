from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from .forms import CustomUserCreationForm

# 1. Importamos el decorador específico para 'staff'
from django.contrib.admin.views.decorators import staff_member_required


# --- Vista de Registro ---
# 2. Añadimos el decorador para proteger la vista
@staff_member_required
def vista_registro_usuario(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            # Nota: Al crear un usuario así, no será 'staff' por defecto.
            # Hay que promoverlo manualmente en el Admin de Django           
            user = form.save()
            # No es necesario loguear al admin como el nuevo usuario.
            # login(request, user) 
            
            # Redirigimos a 'inicio'
            return redirect('inicio') 
    else:
        form = CustomUserCreationForm()
    return render(request, 'gestion_usuarios/registro.html', {'form': form})


# --- Vistas de Login / Logout ---
class CustomLoginView(LoginView):
    template_name = 'gestion_usuarios/login.html'
    # 'inicio' es a donde redirige si ya estás logueado
    redirect_authenticated_user = True 
    # 'inicio' es a donde redirige después de un login exitoso
    next_page = reverse_lazy('inicio') 

class CustomLogoutView(LogoutView):
    # 'login' es a donde redirige después de un logout exitoso
    next_page = reverse_lazy('login')