from django.shortcuts import render

def vista_inicio(request):
    """
    VISTA 1: Página de Inicio (Pública).
    Renderiza la plantilla 'core/inicio.html'.
    """
    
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