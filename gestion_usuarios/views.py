
from .forms import CustomUserCreationForm
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.contrib import messages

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
    template_name = 'registration/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('vista_inicio')

# NUEVA: Vista para el registro de clientes
def registro_cliente(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "¡Cuenta creada con éxito! Ahora puedes iniciar sesión.")
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})