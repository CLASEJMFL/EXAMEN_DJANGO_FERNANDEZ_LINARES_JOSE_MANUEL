# path: sirve para definir una dirección URL.
from django.urls import path
from . import views

urlpatterns = [
    # '': indica que estamos en la dirección principal de esta aplicación. 
    # views.inicio: indica qué función se ejecutará al entrar. 
    # name='inicio': permite identificar esta URL por un nombre.
    path('', views.inicio, name='inicio'),
]


from django.urls import path
from . import views

urlpatterns = [

    # PAGINA DE INICIO
    path('', views.inicio, name='inicio'),

    # LISTAR COMENTARIOS
    path('comentarios/', views.comentario_lista, name='comentario_lista'),

    # CREAR COMENTARIO
    path('comentarios/crear/', views.comentario_crear, name='comentario_crear'),

    # EDITAR COMENTARIO
    path('comentarios/editar/<int:id>/', views.comentario_editar, name='comentario_editar'),

    # ELIMINAR COMENTARIO
    path('comentarios/eliminar/<int:id>/', views.comentario_eliminar, name='comentario_eliminar'),
    
    # CREAR UNA APLICACION MOVIL
    path('aplicaciones/crear/',views.aplicacion_crear,name='aplicacion_crear'),

]
