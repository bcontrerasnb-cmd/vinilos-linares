from django import forms
from django.contrib.auth.models import User

class CustomUserCreationForm(forms.ModelForm):
    """
    Un formulario de creación de usuario personalizado que
    hereda de forms.ModelForm para un control explícito.
    """

    #  Añadimos 'attrs' para que Bootstrap 'form-floating' funcione.
    
    password = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Contraseña'  # Placeholder para 'form-floating'
        })
    )
    password_confirmation = forms.CharField(
        label="Confirmar Contraseña",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirmar Contraseña' # Placeholder para 'form-floating'
        })
    )

    class Meta:
        model = User
        fields = ('username', 'is_staff')
        labels = {
            'username': 'Nombre de Usuario',
            'is_staff': 'Es Administrador (Admin)'
        }
        help_texts = {
            'is_staff': "Marcar solo si este usuario debe tener permisos de administrador."
        }
        widgets = {
            #  Añadimos 'attrs' aquí también para 'username'.
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre de Usuario' # Placeholder para 'form-floating'
            }),
            #    'form-check-input' es la clase de Bootstrap.
            'is_staff': forms.CheckboxInput(attrs={'class': 'form-check-input'})
        }

    def clean_password_confirmation(self):
        """
        Validación para asegurar que las dos contraseñas coincidan.
        """
        password = self.cleaned_data.get("password")
        password_confirmation = self.cleaned_data.get("password_confirmation")
        
        if password and password_confirmation and password != password_confirmation:
            raise forms.ValidationError("Las contraseñas no coinciden.")
        
        return password_confirmation

    def save(self, commit=True):
        """
        Sobrescribimos save() para encriptar la contraseña.
        """
        # Creamos el usuario con username e is_staff, pero sin guardar.
        user = super().save(commit=False)
        
        # Encriptamos la contraseña del formulario.
        user.set_password(self.cleaned_data["password"])
        
        # Guardamos el usuario en la BD.
        if commit:
            user.save()
        return user