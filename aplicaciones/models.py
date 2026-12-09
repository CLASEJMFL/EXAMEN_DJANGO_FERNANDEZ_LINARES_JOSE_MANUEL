
from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


# MODELO PARA ALMACENAR LAS APLICACIONES MOVILES
class AplicacionMovil(models.Model):

    nombre = models.CharField(max_length=100, unique=True)

    fecha_creacion = models.DateField()

    def __str__(self):
        return self.nombre


# MODELO PARA ALMACENAR LOS COMENTARIOS
class Comentario(models.Model):

    comentario = models.TextField()

    # CADA COMENTARIO PERTENECE A UNA APLICACION
    aplicacion = models.ForeignKey(
        AplicacionMovil,
        on_delete=models.CASCADE
    )

    # NOMBRE DEL USUARIO QUE REALIZA EL COMENTARIO
    usuario = models.CharField(max_length=100)

    # PUNTUACION NUMERICA
    puntuacion = models.IntegerField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(10)
        ]
    )

    fecha = models.DateField(default=timezone.localdate)

    def clean(self):
        super().clean()

        # LA FECHA NO PUEDE SER POSTERIOR A HOY
        if self.fecha and self.fecha > timezone.localdate():
            raise ValidationError({
                'fecha': 'La fecha no puede ser posterior a hoy.'
            })

        # LA FECHA DEBE SER POSTERIOR A LA CREACION DE LA APLICACION
        if self.fecha and self.aplicacion_id:
            if self.fecha <= self.aplicacion.fecha_creacion:
                raise ValidationError({
                    'fecha': 'La fecha debe ser posterior a la creación de la aplicación.'
                })

    def __str__(self):
        return f'{self.usuario} - {self.aplicacion}'
