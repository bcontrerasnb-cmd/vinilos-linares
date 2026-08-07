from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import FormularioRegistroCliente, FormularioEditarCliente

# ==========================================
# 1. Vista para registrar un nuevo cliente
# ==========================================
def registro_cliente(request):
    # Si el usuario ya inició sesión, no tiene sentido que se registre de nuevo,
    # así que lo redirigimos a la página de inicio.
    if request.user.is_authenticated:
        return redirect('inicio')

    if request.method == 'POST':
        form = FormularioRegistroCliente(request.POST)
        if form.is_valid():
            # Guardamos el usuario en la base de datos
            usuario = form.save()

            # Iniciamos sesión automáticamente tras el registro
            login(request, usuario)

            # Enviamos un mensaje de éxito (puedes capturarlo en el HTML con SweetAlert o Bootstrap)
            messages.success(request, "¡Cuenta creada con éxito! Bienvenido a Vinilos Linares.")
            return redirect('inicio')
    else:
        form = FormularioRegistroCliente()

    contexto = {
        'form': form,
        'titulo': 'Registrar Cuenta'
    }
    return render(request, 'registro_clientes/registro_cliente.html', contexto)


# ==========================================
# 2. Vista para ver el perfil del cliente
# ==========================================
@login_required
def perfil_usuario(request):
    """
    Vista que muestra los datos del usuario actual y su historial de pedidos.
    Solo accesible si el usuario está logueado.
    """
    # Aquí es donde a futuro cargaremos los pedidos del usuario
    # pedidos = Pedido.objects.filter(usuario=request.user).order_by('-fecha_creacion')

    contexto = {
        'usuario': request.user,
        # 'pedidos': pedidos, # Descomentar cuando exista el modelo Pedido
        'titulo': 'Mi Perfil'
    }
    return render(request, 'registro_clientes/perfil_usuario.html', contexto)


# ==========================================
# 3. Vista para editar el perfil del cliente
# ==========================================
@login_required
def editar_perfil(request):
    """
    Permite al usuario logueado modificar su información personal
    (Teléfono, Dirección, Región, Ciudad, etc.)
    """
    if request.method == 'POST':
        # Pasamos instance=request.user para que el formulario sepa que estamos actualizando
        # a este usuario en particular, no creando uno nuevo.
        form = FormularioEditarCliente(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            messages.success(request, "¡Tu perfil ha sido actualizado correctamente!")
            return redirect('perfil_usuario')
    else:
        # Si es una petición GET, cargamos el formulario con los datos actuales del usuario
        form = FormularioEditarCliente(instance=request.user)

    contexto = {
        'form': form,
        'titulo': 'Editar Mi Perfil'
    }
    return render(request, 'registro_clientes/editar_perfil.html', contexto)
# Create your views here.
