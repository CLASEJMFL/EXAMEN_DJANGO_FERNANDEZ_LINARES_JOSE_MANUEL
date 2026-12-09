from django.shortcuts import render

# VISTA PRINCIPAL DE APLICACIONES
def inicio(request):
    return render(request, 'aplicaciones/inicio.html')