from django.contrib import admin
from django.urls import path, include

# urlpatterns = [] Esta variable es una lista especial que Django busca para saber qué direcciones URL tiene disponibles nuestro proyecto.
# Dentro de ella ponemos todas las rutas.

urlpatterns = [
    #Vamos a separar sus partes:
    #   - 'admin/': es la dirección que escribimos en el navegador.
    #   - admin.site.urls: indica que Django debe utilizar las rutas de su panel de administración.
    path('admin/', admin.site.urls),

    # DIRECCIONES DE LA APLICACIÓN VETERINARIA
    path('veterinaria/', include('veterinaria.urls')),
    path('aplicaciones/', include('aplicaciones.urls')),
    
]