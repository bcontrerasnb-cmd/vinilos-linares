from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from gestion_productos.models import Producto
from .models import Carrito, ItemCarrito

@login_required(login_url='login') # Si no está logueado, lo manda al login
def ver_carrito(request):
    # Obtenemos o creamos el carrito del usuario actual
    carrito, created = Carrito.objects.get_or_create(usuario=request.user)
    return render(request, 'carrito/ver_carrito.html', {'carrito': carrito})

@login_required(login_url='login')
def agregar_producto(request, producto_id):
    producto = get_object_or_404(Producto, pk=producto_id)
    carrito, created = Carrito.objects.get_or_create(usuario=request.user)
    
    # Buscamos si el item ya está en el carrito
    item, item_created = ItemCarrito.objects.get_or_create(carrito=carrito, producto=producto)
    
    if not item_created:
        item.cantidad += 1
        item.save()
        messages.success(request, f"Se agregó otra unidad de {producto.nombre}.")
    else:
        messages.success(request, f"{producto.nombre} agregado al carrito.")
    
    return redirect('ver_carrito')

@login_required(login_url='login')
def eliminar_producto(request, item_id):
    item = get_object_or_404(ItemCarrito, pk=item_id, carrito__usuario=request.user)
    nombre = item.producto.nombre
    item.delete()
    messages.warning(request, f"{nombre} eliminado del carrito.")
    return redirect('ver_carrito')

@login_required(login_url='login')
def restar_producto(request, item_id):
    item = get_object_or_404(ItemCarrito, pk=item_id, carrito__usuario=request.user)
    
    if item.cantidad > 1:
        item.cantidad -= 1
        item.save()
    else:
        item.delete() # Si llega a 0, lo eliminamos
        
    return redirect('ver_carrito')