from django.db import models


class Producto(models.Model):
    """
    Modelo que representa un Producto (Vinilo)
    """
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    imagen = models.ImageField(
        upload_to='imagenes_productos/',
        null=True,
        blank=True,
        help_text="Sube una imagen para el producto (opcional)"
    )
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Cancion(models.Model):
    """
    Modelo para cada canción de un vinilo, con preescucha (máx. 30 seg)
    """
    producto = models.ForeignKey(Producto, related_name='canciones', on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    preescucha = models.FileField(
        upload_to='preescuchas/',
        help_text="Archivo de audio para preescucha (máx. 30 segundos)"
    )

    def __str__(self):
        return f"{self.nombre} ({self.producto.nombre})"


