from django.contrib import admin
from .models import AplicacionMovil, Comentario

# REGISTRAR LOS MODELOS EN EL ADMINISTRADOR
admin.site.register(AplicacionMovil)
admin.site.register(Comentario)