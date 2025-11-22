from django.http import HttpResponse

def inicio(request):
    return HttpResponse("¡Hola Leobardo! Esta es tu primera vista en Django.")