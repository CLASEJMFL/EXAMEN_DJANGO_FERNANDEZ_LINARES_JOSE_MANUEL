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
]