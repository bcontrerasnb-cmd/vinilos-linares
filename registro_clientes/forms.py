from django import forms
from django.contrib.auth.models import User
# Si usaste un modelo de cliente personalizado, impórtalo aquí.

class FormularioRegistroCliente(forms.ModelForm):
    # Aquí van los campos de tu formulario de registro
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']

class FormularioEditarCliente(forms.ModelForm):
    # Aquí van los campos de tu formulario de edición
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']