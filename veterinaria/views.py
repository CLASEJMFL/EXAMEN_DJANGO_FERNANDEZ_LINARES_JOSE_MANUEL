from django.shortcuts import render

# VISTA PRINCIPAL DE VETERINARIA    
def inicio(request):
    return render(request, 'veterinaria/inicio.html')