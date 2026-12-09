# path: sirve para definir una dirección URL.
from django.urls import path
from . import views

urlpatterns = [
    # '': indica que estamos en la dirección principal de esta aplicación. 
    # views.inicio: indica qué función se ejecutará al entrar. 
    # name='inicio': permite identificar esta URL por un nombre.
    path('', views.inicio, name='inicio'),
    
    # LISTAR TODAS LAS INTERVENCIONES
    path(
        'intervenciones/',
        views.intervencion_lista,
        name='intervencion_lista'
    ),

    # CREAR UNA INTERVENCION
    path(
        'intervenciones/crear/',
        views.intervencion_crear,
        name='intervencion_crear'
    ),
    # EDITAR INTERVENCION
    path(
        'intervenciones/editar/<int:id>/', # << EL ID SE SACA DE URL 
        views.intervencion_editar, 
        name='intervencion_editar'
    ),
    # BORRAR INTERVENCION
    path(
        'intervenciones/eliminar/<int:id>/',
        views.intervencion_eliminar,
        name='intervencion_eliminar'
    ),
    # BUSQUEDAS AVANZADAS 
    path(
        'intervenciones/buscar/',
        views.intervencion_buscar,
        name='intervencion_buscar'
    ),
]