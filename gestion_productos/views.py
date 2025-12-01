from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
# Importamos el decorador para 'staff'
from django.contrib.admin.views.decorators import staff_member_required
from .models import Producto, Cancion
from .forms import ProductoForm, CancionForm
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse

# --- Vista de Lista de Productos ---
# Esta vista es pública, todos pueden verla.
def vista_lista_productos(request):
    """
    Esta vista obtiene todos los productos de la base de datos
    y los pasa a la plantilla 'lista_productos.html'.
    """
    productos = Producto.objects.all()
    contexto = {
        'productos': productos,
    }
    return render(request, 'gestion_productos/lista_productos.html', contexto)


# --- Vista de Crear Producto ---
# Protegida: Solo para Admins (staff)
@staff_member_required
def vista_crear_producto(request):
    """
    Esta vista maneja el formulario para crear un nuevo producto.
    """
    if request.method == 'POST':
        # Añadimos request.FILES para manejar la subida de la imagen
        form = ProductoForm(request.POST, request.FILES)

        # Si se está intentando agregar canciones al crear el producto
        if 'agregar_cancion' in request.POST:
            if form.is_valid():
                producto = form.save()
                # Procesar múltiples archivos de preescucha
                files = request.FILES.getlist('preescucha_files')
                created = 0
                for f in files:
                    nombre = f.name.rsplit('.', 1)[0]
                    nueva = Cancion(producto=producto, nombre=nombre, preescucha=f)
                    nueva.save()
                    created += 1
                if created:
                    messages.success(request, f'Se agregaron {created} canción(es) correctamente.')
                else:
                    messages.info(request, 'Producto creado. No se subieron archivos de preescucha.')
                return redirect('editar_producto', pk=producto.pk)
            else:
                messages.error(request, 'Hubo un error al crear el producto. Por favor, revisa los campos.')
        else:
            if form.is_valid():
                # Guardamos el producto
                form.save()
                
                # Mensaje de éxito
                messages.success(request, 'El producto se ha creado correctamente.')
                # Redirigimos a la lista de productos
                return redirect('lista_productos')
            else:
                # Mensaje de error si el formulario no es válido
                messages.error(request, 'Hubo un error al crear el producto. Por favor, revisa los campos.')
    else:
        form = ProductoForm()

    # Pasar cancion_form vacío para que el template muestre el formulario de subida
    from .forms import CancionForm
    cancion_form = CancionForm()

    return render(request, 'gestion_productos/producto_form.html', {
        'form': form,
        'titulo': 'Crear Nuevo Producto',
        'cancion_form': cancion_form,
        'canciones': []
    })


# --- Vista de Editar Producto ---
# Protegida: Solo para Admins (staff)
@staff_member_required
def vista_editar_producto(request, pk):
    """
    Edita un producto y permite agregar canciones con preescucha.
    """
    producto = get_object_or_404(Producto, pk=pk)
    canciones = Cancion.objects.filter(producto=producto)
    
    # Nota: request.POST or None evita tener que validar if request.method == 'POST' para cargar datos
    form = ProductoForm(request.POST or None, request.FILES or None, instance=producto)
    cancion_form = CancionForm()

    if request.method == 'POST':
        # Identificamos qué formulario se envió
        if 'agregar_cancion' in request.POST:
            # Soporte para subida múltiple: revisar si vienen archivos en preescucha_files
            files = request.FILES.getlist('preescucha_files')
            if files:
                created = 0
                for f in files:
                    nombre = f.name.rsplit('.', 1)[0]
                    nueva = Cancion(producto=producto, nombre=nombre, preescucha=f)
                    nueva.save()
                    created += 1
                if created:
                    messages.success(request, f'Se agregaron {created} canción(es) correctamente.')
                else:
                    messages.info(request, 'No se detectaron archivos de preescucha para subir.')
                return redirect('editar_producto', pk=producto.pk)
            # Fallback a procesamiento de un solo archivo vía CancionForm
            cancion_form = CancionForm(request.POST, request.FILES)
            if cancion_form.is_valid():
                nueva_cancion = cancion_form.save(commit=False)
                nueva_cancion.producto = producto
                nueva_cancion.save()
                messages.success(request, 'Canción agregada correctamente.')
                return redirect('editar_producto', pk=producto.pk)
        
        # Si no es agregar canción, asumimos que es editar el producto principal
        elif form.is_valid():
            form.save()
            messages.success(request, f'El producto "{producto.nombre}" se ha actualizado correctamente.')
            return redirect('lista_productos')
        else:
            messages.error(request, 'Hubo un error al actualizar el producto. Por favor, revisa los campos.')

    return render(request, 'gestion_productos/producto_form.html', {
        'form': form,
        'titulo': f'Editar "{producto.nombre}"',
        'canciones': canciones,
        'cancion_form': cancion_form
    })


# --- Vista de Detalles de Producto ---
def vista_detalle_producto(request, pk):
    """
    Muestra los detalles del vinilo y las canciones con preescucha.
    """
    producto = get_object_or_404(Producto, pk=pk)
    canciones = Cancion.objects.filter(producto=producto)
    return render(request, 'gestion_productos/detalle_producto.html', {
        'producto': producto,
        'canciones': canciones
    })


# --- Vista de Eliminar Producto ---
# Protegida: Solo para Admins (staff)
@staff_member_required
def vista_eliminar_producto(request, pk):
    """
    Esta vista maneja la confirmación y eliminación de un producto.
    """
    producto = get_object_or_404(Producto, pk=pk)
    
    if request.method == 'POST':
        producto.delete()
        return redirect('lista_productos')
        
    return render(request, 'gestion_productos/producto_confirm_delete.html', {
        'producto': producto
    })

def buscar_productos(request):
        # Obtenemos el texto de la búsqueda (lo llamamos 'q' en el input del HTML)
        query = request.GET.get('q')
        productos = []

        if query:
            # Filtramos si el nombre CONTIENE la query O la descripción CONTIENE la query
            productos = Producto.objects.filter(
                Q(nombre__icontains=query) | Q(descripcion__icontains=query)
            )
        
        return render(request, 'gestion_productos/buscar_resultados.html', {
            'productos': productos,
            'query': query
        })

def buscar_productos_api(request):
    query = request.GET.get('q', '')
    resultados = []
    
    if len(query) > 1: # Solo buscar si escribe más de 1 letra
        productos = Producto.objects.filter(
            Q(nombre__icontains=query) | Q(descripcion__icontains=query)
        )[:5] # Limitamos a 5 resultados para no saturar el desplegable
        
        for p in productos:
            # Preparamos la imagen (o usamos una por defecto si no tiene)
            imagen_url = p.imagen.url if p.imagen else ''
            
            resultados.append({
                'id': p.id,
                'nombre': p.nombre,
                'precio': p.precio,
                'imagen': imagen_url,
            })
            
    return JsonResponse({'resultados': resultados})