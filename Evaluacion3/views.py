from django.http import HttpResponse

def pagina_inicio(request):
    return HttpResponse("Bienvenido")

def gestion_usuarios(request):
    return HttpResponse("Usuarios")

def gestion_productos(request):
    return HttpResponse("Productos")

