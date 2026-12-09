# IMPORTAMOS FORMS, QUE NOS PERMITE CREAR FORMULARIOS EN DJANGO
from django import forms

# IMPORTAMOS EL MODELO INTERVENCION QUE HEMOS CREADO EN MODELS.PY
from .models import Intervencion, Animal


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
    
from .models import Intervencion, Animal


# Por que el formulario de búsqueda no crea ni modifica registros de la base de datos. 
# Solo recoge criterios para filtrar información.

class IntervencionBusquedaForm(forms.Form):

    # NIVEL DE RIESGO MINIMO
    riesgo_min = forms.IntegerField(
        required=False,
        label='Riesgo mínimo'
    )

    # NIVEL DE RIESGO MAXIMO
    riesgo_max = forms.IntegerField(
        required=False,
        label='Riesgo máximo'
    )

    # FECHA INICIAL
    fecha_desde = forms.DateField(
        required=False,
        label='Fecha desde',
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    # FECHA FINAL
    fecha_hasta = forms.DateField(
        required=False,
        label='Fecha hasta',
        widget=forms.DateInput(attrs={'type': 'date'})
    )
