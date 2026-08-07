from django.shortcuts import render

from django.shortcuts import render

def vista_inicio(request):
    """
    Renderiza la página principal del sistema.
    Apunta exactamente al archivo home.html que indicaste.
    """
    return render(request, 'home.html')
    
    contexto = {
        'titulo_placeholder': 'Nombre del Emprendimiento',
        'descripcion_placeholder': 'Somos una empresa de Linares dedicada a...'
    }
    return render(request, 'core/inicio.html', contexto)

def vista_acerca_de(request):
    """
    Vista simple 'Acerca de' (opcional).
    """
    return render(request, 'core/acerca_de.html')