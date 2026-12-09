from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator
from django.utils import timezone
from django.db import models

class Animal(models.Model):

    # ASÍ SE UTILIZA UNA CLASE CHOICES PARA PODER ELEGIR ENTRE VARIAS OPCIONES
    class Especie(models.TextChoices):
        MAMIFERO = 'MAMIFERO', 'Mamífero'
        REPTIL = 'REPTIL', 'Reptil'
        AVE = 'AVE', 'Ave'

    # MAX_LENGTH INDICA EL TAMAÑO MÁXIMO DEL CAMPO.
    # TAMBIÉN EXISTE validators=[MinLengthValidator(x)] PARA ESTABLECER UNA LONGITUD MÍNIMA.
    # ^ MUY IMPORTANTE ESTO ME LO DIO EL CHAT EL DIA ANTES DEL EXAMEN PERO NO ME ACUERDO SI LA DIMOS
    nombre = models.CharField(
        max_length=100
    )

    especie = models.CharField(
        max_length=10,
        choices=Especie.choices
    )

    # VERBOSE_NAME PERSONALIZA CÓMO SE MUESTRA EL CAMPO
    # EN LOS FORMULARIOS Y EN LA ADMINISTRACIÓN.
    fecha_nacimiento = models.DateField(
        verbose_name="Fecha de nacimiento"
    )

    def clean(self):
        super().clean()

        # COMPRUEBA QUE EL CAMPO TENGA UN VALOR.
        if self.fecha_nacimiento:

            # COMPRUEBA QUE LA FECHA SEA MAYOR O IGUAL A LA FECHA ACTUAL.
            # SI SE CUMPLE, LANZA UN ERROR DE VALIDACIÓN.
            if self.fecha_nacimiento >= timezone.localdate():
                raise ValidationError({
                    'fecha_nacimiento': 'La fecha de nacimiento debe ser anterior a hoy.'
                })

    def __str__(self):
        return self.nombre

class Intervencion(models.Model):

    # OPCIONES DISPONIBLES PARA EL TIPO DE INTERVENCIÓN
    class TipoIntervencion(models.TextChoices):
        CONSULTA = 'CONSULTA', 'Consulta'
        VACUNACION = 'VACUNACION', 'Vacunación'
        CIRUGIA = 'CIRUGIA', 'Cirugía'
        REVISION = 'REVISION', 'Revisión'

    # NOMBRE OBLIGATORIO Y ÚNICO
    nombre = models.CharField(
        max_length=100,
        unique=True
    )

    # DESCRIPCIÓN CON UN MÍNIMO DE 100 CARACTERES
    descripcion = models.TextField(
        validators=[MinLengthValidator(100)]
    )

    # TIPO DE INTERVENCIÓN
    tipo = models.CharField(
        max_length=20,
        choices=TipoIntervencion.choices
    )

    # ANIMALES RELACIONADOS CON ESTA INTERVENCIÓN
    # UNA INTERVENCIÓN PUEDE TENER VARIOS ANIMALES
    # Y UN ANIMAL PUEDE TENER VARIAS INTERVENCIONES
    animales = models.ManyToManyField(Animal)

    # NIVEL DE RIESGO ENTRE 0 Y 10
    nivel_riesgo = models.IntegerField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(10)
        ]
    )

    # FECHA EN LA QUE SE REALIZARÁ LA INTERVENCIÓN
    fecha_programada = models.DateField()

    # FECHA PREVISTA DE RECUPERACIÓN
    fecha_recuperacion = models.DateField()

    # INDICA SI LA INTERVENCIÓN ESTÁ COMPLETADA
    completada = models.BooleanField(default=False)

    def clean(self):
        super().clean()

        # LA FECHA DE RECUPERACIÓN NO PUEDE SER ANTERIOR A HOY
        if self.fecha_recuperacion:
            if self.fecha_recuperacion < timezone.localdate():
                raise ValidationError({
                    'fecha_recuperacion': 'La fecha de recuperación debe ser igual o posterior a hoy.'
                })

        # LA FECHA PROGRAMADA DEBE SER ANTERIOR A LA DE RECUPERACIÓN
        if self.fecha_programada and self.fecha_recuperacion:
            if self.fecha_programada >= self.fecha_recuperacion:
                raise ValidationError({
                    'fecha_programada': 'La fecha programada debe ser anterior a la fecha de recuperación.'
                })

    def __str__(self):
        return self.nombre
