# IMPORTAMOS FORMS, QUE NOS PERMITE CREAR FORMULARIOS EN DJANGO
from django import forms

# IMPORTAMOS EL MODELO INTERVENCION QUE HEMOS CREADO EN MODELS.PY
from .models import Intervencion


# CREAMOS UN FORMULARIO BASADO EN UN MODELO
# MODELFORM GENERA AUTOMÁTICAMENTE LOS CAMPOS DEL FORMULARIO
class IntervencionForm(forms.ModelForm):

    # META CONTIENE LA CONFIGURACIÓN DEL FORMULARIO
    class Meta:

        # INDICAMOS QUE EL FORMULARIO UTILIZARÁ EL MODELO INTERVENCION
        model = Intervencion

        # INDICAMOS LOS CAMPOS DEL MODELO QUE QUEREMOS MOSTRAR
        # EL ORDEN DE ESTA LISTA SERÁ EL ORDEN DE LOS CAMPOS DEL FORMULARIO
        fields = [
            'nombre',
            'descripcion',
            'tipo',
            'animales',
            'nivel_riesgo',
            'fecha_programada',
            'fecha_recuperacion',
            'completada',
        ]

        # WIDGETS PERMITE PERSONALIZAR CÓMO SE MUESTRAN LOS CAMPOS
        widgets = {

            # MOSTRAMOS UN SELECTOR DE FECHA PARA LA FECHA PROGRAMADA
            'fecha_programada': forms.DateInput(
                # TYPE DATE HACE QUE EL NAVEGADOR MUESTRE UN CALENDARIO
                attrs={'type': 'date'}
            ),

            # MOSTRAMOS UN SELECTOR DE FECHA PARA LA FECHA DE RECUPERACIÓN
            'fecha_recuperacion': forms.DateInput(
                attrs={'type': 'date'}
            ),

            # MOSTRAMOS LOS ANIMALES COMO CASILLAS DE SELECCIÓN
            # ASÍ PODEMOS SELECCIONAR UNO O VARIOS ANIMALES
            'animales': forms.CheckboxSelectMultiple(),
        }