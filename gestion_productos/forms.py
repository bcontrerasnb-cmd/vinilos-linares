
from django import forms
from .models import Producto, Cancion


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'imagen']
        labels = {
            'nombre': 'Nombre del Producto/Servicio',
            'descripcion': 'Descripción detallada',
            'precio': 'Precio (CLP)',
            'imagen': 'Imagen del Producto',
        }
        help_texts = {
            'imagen': 'Sube una imagen representativa (opcional).'
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class CancionForm(forms.ModelForm):
    class Meta:
        model = Cancion
        fields = ['nombre', 'preescucha']
        labels = {
            'nombre': 'Nombre de la Canción',
            'preescucha': 'Archivo de preescucha (máx. 30 seg)',
        }
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'preescucha': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
