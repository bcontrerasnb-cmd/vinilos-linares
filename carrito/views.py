from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from gestion_productos.models import Producto
from .models import Carrito, ItemCarrito

@login_required
def ver_carrito(request):
    carrito, created = Carrito.objects.get_or_create(usuario=request.user)
    total_carrito = sum(item.subtotal for item in carrito.items.all())

    contexto = {
        'carrito': carrito,
        'total_carrito': total_carrito,
    }
    return render(request, 'carrito/carrito.html', contexto)

@login_required
def agregar_al_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    carrito, created = Carrito.objects.get_or_create(usuario=request.user)
    item, item_created = ItemCarrito.objects.get_or_create(carrito=carrito, producto=producto)

    if not item_created:
        item.cantidad += 1
        item.save()

    messages.success(request, f"¡{producto.nombre} agregado al carrito!")
    return redirect('ver_carrito')

@login_required
def restar_del_carrito(request, item_id):
    item = get_object_or_404(ItemCarrito, id=item_id, carrito__usuario=request.user)
    if item.cantidad > 1:
        item.cantidad -= 1
        item.save()
    else:
        item.delete()
    return redirect('ver_carrito')

@login_required
def eliminar_del_carrito(request, item_id):
    item = get_object_or_404(ItemCarrito, id=item_id, carrito__usuario=request.user)
    item.delete()
    messages.info(request, "Producto eliminado del carrito.")
    return redirect('ver_carrito')

@login_required
def checkout(request):
    carrito = get_object_or_404(Carrito, usuario=request.user)
    total_carrito = sum(item.subtotal for item in carrito.items.all())

    if request.method == 'POST':
        # Vaciar el carrito de la base de datos tras confirmar la compra
        carrito.items.all().delete()
        messages.success(request, "¡Compra realizada con éxito! Gracias por tu preferencia.")
        return redirect('vista_inicio')

    contexto = {
        'carrito': carrito,
        'total_carrito': total_carrito,
    }
    return render(request, 'carrito/checkout.html', contexto)