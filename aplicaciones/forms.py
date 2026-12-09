
from django import forms
from .models import AplicacionMovil, Comentario


# FORMULARIO PARA CREAR APLICACIONES MOVILES
class AplicacionMovilForm(forms.ModelForm):

    class Meta:
        model = AplicacionMovil
        fields = [
            'nombre',
            'fecha_creacion',
        ]

        widgets = {
            'fecha_creacion': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }


# FORMULARIO PARA CREAR Y EDITAR COMENTARIOS
class ComentarioForm(forms.ModelForm):

    class Meta:
        model = Comentario
        fields = [
            'comentario',
            'aplicacion',
            'usuario',
            'puntuacion',
            'fecha',
        ]

        widgets = {
            'fecha': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }
