from django.shortcuts import render, redirect, get_object_or_404
from .models import Comentario, AplicacionMovil
from .forms import ComentarioForm, AplicacionMovilForm
# VISTA PRINCIPAL DE APLICACIONES
def inicio(request):
    return render(request, 'aplicaciones/inicio.html')

# LISTAR TODOS LOS COMENTARIOS
def comentario_lista(request):
    comentarios = Comentario.objects.all()

    return render(
        request,
        'aplicaciones/comentario_lista.html',
        {'comentarios': comentarios}
    )
    
# CREAR UN COMENTARIO
def comentario_crear(request):

    if request.method == 'POST':
        form = ComentarioForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('comentario_lista')

    else:
        form = ComentarioForm()

    return render(
        request,
        'aplicaciones/comentario_form.html',
        {'form': form}
    )
# EDITAR UN COMENTARIO
def comentario_editar(request, id):

    # BUSCAMOS EL COMENTARIO POR SU ID
    comentario = get_object_or_404(Comentario, id=id)

    if request.method == 'POST':
        # CARGAMOS LOS DATOS DEL FORMULARIO
        form = ComentarioForm(request.POST, instance=comentario)

        if form.is_valid():
            form.save()
            return redirect('comentario_lista')

    else:
        # MOSTRAMOS EL FORMULARIO CON LOS DATOS ACTUALES
        form = ComentarioForm(instance=comentario)

    return render(
        request,
        'aplicaciones/comentario_form.html',
        {'form': form}
    )
# ELIMINAR UN COMENTARIO
def comentario_eliminar(request, id):

    comentario = get_object_or_404(Comentario, id=id)

    if request.method == 'POST':
        comentario.delete()
        return redirect('comentario_lista')

    return render(
        request,
        'aplicaciones/comentario_eliminar.html',
        {'comentario': comentario}
    )
    
# CREAR UNA APLICACION MOVIL
def aplicacion_crear(request):

    if request.method == 'POST':

        # RECIBIMOS LOS DATOS DEL FORMULARIO
        form = AplicacionMovilForm(request.POST)

        if form.is_valid():

            # GUARDAMOS LA APLICACION
            form.save()

            return redirect('inicio')

    else:

        # MOSTRAMOS EL FORMULARIO VACIO
        form = AplicacionMovilForm()

    return render(
        request,
        'aplicaciones/aplicacion_form.html',
        {'form': form}
    )