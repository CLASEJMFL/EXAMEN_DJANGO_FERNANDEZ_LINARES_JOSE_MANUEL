from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Animal, Intervencion

# REGISTRAMOS LOS MODELOS EN EL PANEL DE ADMINISTRACIÓN
admin.site.register(Animal)
admin.site.register(Intervencion)