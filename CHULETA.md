# CHULETA DJANGO – GUÍA PRÁCTICA PARA EL EXAMEN

## 1. Crear un proyecto Django

### Crear entorno virtual

Windows (PowerShell):

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Instalar Django

```bash
python -m pip install django
```

### Crear proyecto

```bash
django-admin startproject config .
```

El punto final indica que el proyecto se crea en la carpeta actual.

### Crear aplicación

```bash
python manage.py startapp nombre_app
```

### Registrar aplicación

En `config/settings.py`, dentro de `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...
    'nombre_app',
]
```

---

## 2. Crear modelos – models.py

Los modelos representan las tablas de la base de datos.

```python
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Producto(models.Model):

    nombre = models.CharField(max_length=100)

    descripcion = models.TextField()

    precio = models.DecimalField(max_digits=8, decimal_places=2)

    cantidad = models.IntegerField()

    fecha = models.DateField()

    def __str__(self):
        return self.nombre
```

### Tipos de campos habituales

| Campo | Uso |
|---|---|
| `CharField` | Texto corto. |
| `TextField` | Texto largo. |
| `IntegerField` | Números enteros. |
| `DecimalField` | Números decimales. |
| `DateField` | Fechas. |
| `DateTimeField` | Fecha y hora. |
| `BooleanField` | Verdadero o falso. |
| `ForeignKey` | Relación entre modelos. |

### Relaciones entre modelos

```python
categoria = models.ForeignKey(
    Categoria,
    on_delete=models.CASCADE
)
```

`ForeignKey` permite relacionar varios registros con uno de otro modelo.

`CASCADE` elimina los registros relacionados cuando se elimina el registro principal.

### Validaciones

```python
from django.core.validators import MinValueValidator, MaxValueValidator

puntuacion = models.IntegerField(
    validators=[
        MinValueValidator(0),
        MaxValueValidator(10)
    ]
)
```

### Validaciones personalizadas

```python
from django.core.exceptions import ValidationError

def clean(self):
    super().clean()

    if self.precio < 0:
        raise ValidationError({
            'precio': 'El precio no puede ser negativo.'
        })
```

### Crear las tablas en la base de datos

Cada vez que modificamos los modelos:

```bash
python manage.py makemigrations
python manage.py migrate
```

- `makemigrations`: prepara los cambios.
- `migrate`: aplica los cambios a la base de datos.

---

## 3. Crear formularios – forms.py

Los formularios permiten introducir datos desde HTML.

Crear `forms.py` dentro de la aplicación:

```python
from django import forms
from .models import Producto

class ProductoForm(forms.ModelForm):

    class Meta:
        model = Producto

        fields = [
            'nombre',
            'descripcion',
            'precio',
            'cantidad',
            'fecha'
        ]
```

### ¿Qué es ModelForm?

Genera automáticamente un formulario utilizando los campos de un modelo.

- `model`: indica qué modelo utiliza.
- `fields`: indica qué campos aparecen.
- `widgets`: permite personalizar cómo se muestran los campos.

### Personalizar un campo de fecha

```python
widgets = {
    'fecha': forms.DateInput(
        attrs={'type': 'date'}
    ),
}
```

---

## 4. Crear vistas – views.py

Las vistas contienen la lógica de funcionamiento.

### Imports habituales

```python
from django.shortcuts import render, redirect, get_object_or_404
from .models import Producto
from .forms import ProductoForm
```

### LISTAR

```python
def producto_lista(request):

    productos = Producto.objects.all()

    return render(
        request,
        'nombre_app/producto_lista.html',
        {'productos': productos}
    )
```

`objects.all()` obtiene todos los registros.

### CREAR

```python
def producto_crear(request):

    if request.method == 'POST':

        form = ProductoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('producto_lista')

    else:
        form = ProductoForm()

    return render(
        request,
        'nombre_app/producto_form.html',
        {'form': form}
    )
```

### EDITAR

```python
def producto_editar(request, id):

    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':

        form = ProductoForm(request.POST, instance=producto)

        if form.is_valid():
            form.save()
            return redirect('producto_lista')

    else:
        form = ProductoForm(instance=producto)

    return render(
        request,
        'nombre_app/producto_form.html',
        {'form': form}
    )
```

**Diferencia fundamental:** `instance=producto` indica que queremos modificar un registro existente y no crear uno nuevo.

### ELIMINAR

```python
def producto_eliminar(request, id):

    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        producto.delete()
        return redirect('producto_lista')

    return render(
        request,
        'nombre_app/producto_eliminar.html',
        {'producto': producto}
    )
```

### BUSCAR

```python
def producto_buscar(request):

    productos = Producto.objects.all()

    nombre = request.GET.get('nombre')

    if nombre:
        productos = productos.filter(
            nombre__icontains=nombre
        )

    return render(
        request,
        'nombre_app/producto_lista.html',
        {'productos': productos}
    )
```

---

## 5. Consultas a la base de datos

Son fundamentales para las búsquedas avanzadas.

| Consulta | Significado |
|---|---|
| `objects.all()` | Todos los registros. |
| `objects.get(id=1)` | Un registro concreto. |
| `objects.filter(cantidad=5)` | Filtrar por igualdad. |
| `nombre__icontains='movil'` | Contiene un texto, sin distinguir mayúsculas. |
| `precio__gt=10` | Mayor que 10. |
| `precio__gte=10` | Mayor o igual que 10. |
| `precio__lt=10` | Menor que 10. |
| `precio__lte=10` | Menor o igual que 10. |
| `fecha__range=(inicio, fin)` | Entre dos fechas. |
| `objects.order_by('nombre')` | Orden ascendente. |
| `objects.order_by('-fecha')` | Orden descendente. |

### Combinar filtros

```python
productos = Producto.objects.filter(
    nombre__icontains=nombre,
    precio__gte=precio_minimo,
    fecha__range=(fecha_inicio, fecha_fin)
)
```

Los filtros se combinan mediante AND: deben cumplirse todos.

---

## 6. Crear URLs – urls.py

Dentro de cada aplicación:

```python
from django.urls import path
from . import views

urlpatterns = [

    path('', views.producto_lista, name='producto_lista'),

    path('crear/', views.producto_crear, name='producto_crear'),

    path('editar/<int:id>/', views.producto_editar, name='producto_editar'),

    path('eliminar/<int:id>/', views.producto_eliminar, name='producto_eliminar'),

]
```

### Conectar la aplicación al proyecto

En `config/urls.py`:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('productos/', include('nombre_app.urls')),
]
```

La ruta completa para crear sería:

`/productos/crear/`

### ¿Para qué sirve name?

Permite identificar una URL sin escribir su dirección completa.

En una plantilla:

```django
{% url 'producto_lista' %}
```

---

## 7. Crear plantillas HTML

Las plantillas se guardan en:

```text
nombre_app/
    templates/
        nombre_app/
            base.html
            producto_lista.html
            producto_form.html
            producto_eliminar.html
```

### Plantilla base

```html
<!DOCTYPE html>
<html lang="es">

<head>
    <meta charset="UTF-8">
    <title>Mi aplicación</title>
</head>

<body>

    <header>
        <h1>Mi aplicación</h1>
    </header>

    <main>
        {% block contenido %}
        {% endblock %}
    </main>

    <footer>
        <p>Fin de la página</p>
    </footer>

</body>
</html>
```

### Heredar de una plantilla base

En las demás plantillas:

```django
{% extends 'nombre_app/base.html' %}

{% block contenido %}

    <h2>Contenido de la página</h2>

{% endblock %}
```

`extends` hereda la estructura y `block` introduce el contenido específico.

### Mostrar datos

```django
{{ producto.nombre }}
{{ producto.precio }}
```

### Recorrer registros

```django
{% for producto in productos %}

    <p>{{ producto.nombre }}</p>

{% empty %}

    <p>No hay productos.</p>

{% endfor %}
```

### Mostrar un formulario

```django
<form method="POST">

    {% csrf_token %}

    {{ form.as_p }}

    <button type="submit">Guardar</button>

</form>
```

### Enlaces

```django
<a href="{% url 'producto_crear' %}">
    Crear producto
</a>
```

---

## 8. Métodos HTTP

| Método | Uso habitual |
|---|---|
| GET | Consultar o mostrar información. |
| POST | Crear o enviar información. |
| PUT | Sustituir un recurso completo. |
| PATCH | Modificar parcialmente un recurso. |
| DELETE | Eliminar un recurso. |

En Django con formularios HTML tradicionales se utilizan principalmente GET y POST.

Los formularios HTML no envían PUT, PATCH o DELETE directamente. Para implementar esos métodos normalmente se utiliza una API, por ejemplo, con Django REST Framework.

---

## 9. Ejecutar y comprobar el proyecto

### Comprobar errores

```bash
python manage.py check
```

### Crear migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### Arrancar servidor

```bash
python manage.py runserver
```

Abrir:

`http://127.0.0.1:8000/`

### En Windows, activar el entorno virtual

```powershell
.\venv\Scripts\Activate.ps1
```

---

## 10. Orden recomendado para resolver un examen Django

Cuando te den un enunciado nuevo, sigue este orden:

1. Leer el enunciado y localizar entidades, campos y relaciones.
2. Crear los modelos en `models.py`.
3. Añadir validaciones.
4. Ejecutar `makemigrations` y `migrate`.
5. Crear los formularios en `forms.py`.
6. Crear las vistas en `views.py`.
7. Crear las rutas en `urls.py`.
8. Conectar las rutas desde `config/urls.py`.
9. Crear la plantilla `base.html`.
10. Crear las plantillas de listado, formulario y eliminación.
11. Implementar búsquedas y filtros.
12. Ejecutar `python manage.py check`.
13. Probar todas las operaciones en el navegador.

## 11. Las diferencias que debes memorizar

| Elemento | Pregunta que responde |
|---|---|
| Modelo | ¿Qué datos guardo? |
| Formulario | ¿Cómo introduzco los datos? |
| Vista | ¿Qué tiene que hacer Django? |
| URL | ¿A qué vista voy? |
| Plantilla | ¿Qué ve el usuario? |
| Migración | ¿Cómo actualizo la base de datos? |

**Regla de oro:** Modelo → Formulario → Vista → URL → Plantilla → Prueba.

Si entiendes qué hace cada parte, podrás construir aplicaciones diferentes sin memorizar todo el código.