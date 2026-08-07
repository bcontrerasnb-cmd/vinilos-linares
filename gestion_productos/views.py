from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from .models import Producto, Cancion
from .forms import ProductoForm

def vista_lista_productos(request):
    query = request.GET.get('q', '')
    if query:
        productos = Producto.objects.filter(nombre__icontains=query)
    else:
        productos = Producto.objects.all()
    return render(request, 'gestion_productos/lista_productos.html', {'productos': productos, 'query': query})

def vista_detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    return render(request, 'gestion_productos/detalle_producto.html', {'producto': producto})

@staff_member_required
def vista_crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            producto = form.save()

            # Procesar múltiples archivos de audio nuevos
            archivos = request.FILES.getlist('preescucha_files')
            for archivo in archivos:
                Cancion.objects.create(
                    producto=producto,
                    nombre=archivo.name.split('.')[0], # Toma el nombre del archivo sin la extensión
                    preescucha=archivo
                )

            messages.success(request, "¡Producto creado con éxito!")
            return redirect('lista_productos')
    else:
        form = ProductoForm()

    contexto = {
        'form': form,
        'titulo': 'Crear Nuevo Producto'
    }
    return render(request, 'gestion_productos/producto_form.html', contexto)

@staff_member_required
def vista_editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)

    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()

            # 1. Eliminar las canciones que el administrador marcó con la casilla
            canciones_a_eliminar = request.POST.getlist('eliminar_cancion')
            if canciones_a_eliminar:
                Cancion.objects.filter(id__in=canciones_a_eliminar).delete()

            # 2. Agregar nuevas canciones (si subió alguna)
            archivos = request.FILES.getlist('preescucha_files')
            for archivo in archivos:
                Cancion.objects.create(
                    producto=producto,
                    nombre=archivo.name.split('.')[0],
                    preescucha=archivo
                )

            messages.success(request, "Producto actualizado correctamente.")
            return redirect('lista_productos')
    else:
        form = ProductoForm(instance=producto)

    contexto = {
        'form': form,
        'titulo': 'Editar Producto',
        'producto': producto, # Pasamos el producto para ver sus canciones en el HTML
    }
    return render(request, 'gestion_productos/producto_form.html', contexto)

@staff_member_required
def vista_eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, "Producto eliminado del catálogo.")
        return redirect('lista_productos')

    return render(request, 'gestion_productos/eliminar_producto.html', {'producto': producto})