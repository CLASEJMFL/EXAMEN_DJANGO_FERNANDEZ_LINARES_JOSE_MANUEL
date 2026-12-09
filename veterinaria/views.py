
# IMPORTAMOS RENDER PARA MOSTRAR PLANTILLAS HTML
# IMPORTAMOS REDIRECT PARA REDIRIGIR A OTRA URL
from django.shortcuts import render, redirect

# IMPORTAMOS EL MODELO INTERVENCION
from .models import Intervencion

# IMPORTAMOS EL FORMULARIO QUE HEMOS CREADO
from .forms import IntervencionForm


# VISTA PRINCIPAL DE VETERINARIA
def inicio(request):
    return render(request, 'veterinaria/inicio.html')


# VISTA PARA MOSTRAR TODAS LAS INTERVENCIONES
def intervencion_lista(request):

    # OBTENEMOS TODAS LAS INTERVENCIONES DE LA BASE DE DATOS
    intervenciones = Intervencion.objects.all()

    # ENVIAMOS LAS INTERVENCIONES A LA PLANTILLA HTML
    return render(
        request,
        'veterinaria/intervencion_lista.html',
        {'intervenciones': intervenciones}
    )


# VISTA PARA CREAR UNA NUEVA INTERVENCION
def intervencion_crear(request):

    # COMPROBAMOS SI EL USUARIO HA ENVIADO EL FORMULARIO
    if request.method == 'POST':

        # RECOGEMOS LOS DATOS QUE HA ENVIADO EL USUARIO
        form = IntervencionForm(request.POST)

        # COMPROBAMOS SI LOS DATOS SON VALIDOS
        if form.is_valid():

            # GUARDAMOS LA NUEVA INTERVENCION EN LA BASE DE DATOS
            form.save()

            # REDIRIGIMOS AL LISTADO DE INTERVENCIONES
            return redirect('intervencion_lista')

    else:

        # SI ES GET, MOSTRAMOS UN FORMULARIO VACIO
        form = IntervencionForm()

    # MOSTRAMOS LA PLANTILLA CON EL FORMULARIO
    return render(
        request,
        'veterinaria/intervencion_form.html',
        {'form': form}
    )
