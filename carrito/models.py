from django.db import models
from django.contrib.auth.models import User
from gestion_productos.models import Producto

class Carrito(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='carrito')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Carrito de {self.usuario.username}"

    @property
    def total_acumulado(self):
        """Calcula el precio total de todo el carrito"""
        total = 0
        for item in self.items.all():
            total += item.subtotal
        return total

class ItemCarrito(models.Model):
    carrito = models.ForeignKey(Carrito, related_name='items', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.cantidad} x {self.producto.nombre}"

    @property
    def subtotal(self):
        """Calcula el precio por la cantidad de este item"""
        return self.producto.precio * self.cantidad