
# IMPORTAMOS RENDER PARA MOSTRAR PLANTILLAS HTML
# IMPORTAMOS REDIRECT PARA REDIRIGIR A OTRA URL
from django.shortcuts import render, redirect


# IMPORTAMOS EL MODELO INTERVENCION
from .models import Intervencion

# IMPORTAMOS EL FORMULARIO QUE HEMOS CREADO
from .forms import IntervencionForm, IntervencionBusquedaForm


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


def intervencion_editar(request, id):
    # BUSCAMOS LA INTERVENCION QUE QUEREMOS EDITAR
    intervencion = Intervencion.objects.get(id=id)

    # SI EL FORMULARIO SE HA ENVIADO
    if request.method == 'POST':
        # CARGAMOS LOS DATOS EN LA INSTANCIA EXISTENTE
        form = IntervencionForm(request.POST, instance=intervencion)

        # COMPROBAMOS SI LOS DATOS SON VALIDOS
        if form.is_valid():
            # GUARDAMOS LOS CAMBIOS
            form.save()

            # VOLVEMOS AL LISTADO
            return redirect('intervencion_lista')

    else:
        # MOSTRAMOS EL FORMULARIO CON LOS DATOS ACTUALES
        form = IntervencionForm(instance=intervencion)

    # MOSTRAMOS LA PLANTILLA DE EDICION
    return render(
        request,
        'veterinaria/intervencion_form.html',
        {'form': form}
    )
    
# Crear la vista para eliminar
def intervencion_eliminar(request, id):
    # BUSCAMOS LA INTERVENCION POR SU ID
    intervencion = Intervencion.objects.get(id=id)

    # SI EL USUARIO CONFIRMA LA ELIMINACION
    if request.method == 'POST':
        # ELIMINAMOS LA INTERVENCION
        intervencion.delete()

        # VOLVEMOS AL LISTADO
        return redirect('intervencion_lista')

    # MOSTRAMOS LA PAGINA DE CONFIRMACION
    return render(
        request,
        'veterinaria/intervencion_eliminar.html',
        {'intervencion': intervencion}
    )   


def intervencion_buscar(request):

    # CREAMOS EL FORMULARIO CON LOS DATOS RECIBIDOS
    form = IntervencionBusquedaForm(request.GET)

    # OBTENEMOS TODAS LAS INTERVENCIONES
    intervenciones = Intervencion.objects.all()

    # COMPROBAMOS SI EL FORMULARIO ES VALIDO
    if form.is_valid():

        # OBTENEMOS EL RIESGO MINIMO Y MAXIMO
        riesgo_min = form.cleaned_data['riesgo_min']
        riesgo_max = form.cleaned_data['riesgo_max']

        # FILTRAMOS POR RIESGO MINIMO
        if riesgo_min is not None:
            intervenciones = intervenciones.filter(
                nivel_riesgo__gte=riesgo_min
            )

        # FILTRAMOS POR RIESGO MAXIMO
        if riesgo_max is not None:
            intervenciones = intervenciones.filter(
                nivel_riesgo__lte=riesgo_max
            )

        # OBTENEMOS LAS FECHAS
        fecha_desde = form.cleaned_data['fecha_desde']
        fecha_hasta = form.cleaned_data['fecha_hasta']

        # FILTRAMOS POR FECHA INICIAL
        if fecha_desde:
            intervenciones = intervenciones.filter(
                fecha_programada__gte=fecha_desde
            )

        # FILTRAMOS POR FECHA FINAL
        if fecha_hasta:
            intervenciones = intervenciones.filter(
                fecha_programada__lte=fecha_hasta
            )

    # MOSTRAMOS LOS RESULTADOS
    return render(
        request,
        'veterinaria/intervencion_buscar.html',
        {
            'form': form,
            'intervenciones': intervenciones
        }
    )
