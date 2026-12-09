| |
| :--- |
| <span style="color: red;">IMPORTANTE TODO LO QUE NO PONGA EXAMEN_(NOMBRE APLICACION)_(MI NOMBRE Y APELLIDOS) LO HICE CON LA IA PARA TENERLO DE APUNTES NO TOMARLO COMO REFERENCIA)</span> |
| |

ACTIVAR ENTORNO VIRTUAL >> source venv/bin/activate
DESACTIVAR ENTORNO VIRTUAL >> deactivate
CREAR EL VENV python -m venv venv

CREAR APLICACIONES >> python manage.py startapp X 

COMPROBAR SI HAY ERRORES >> python manage.py check

CREAR LA BASE DE DATOS >> python manage.py makemigrations | python manage.py migrate / en casa cambiar python por py

ARRANCAR SERVER >> python manage.py runserver

# Referencia de Modelos, Campos y Validadores en Django

| Código / Campo Django | Equivalente SQL / Tipo | ¿Para qué sirve? |
| :--- | :--- | :--- |
| `CharField` | `VARCHAR` | Guarda cadenas de texto cortas (requiere longitud máxima). |
| `TextField` | `TEXT` | Permite guardar textos largos. |
| `IntegerField` | `INTEGER` | Guarda números enteros. |
| `FloatField` | `REAL` | Guarda números con decimales. |
| `DateField` | `DATE` | Guarda fechas. |
| `BooleanField` | `BOOLEAN` | Guarda valores de verdadero (`True`) o falso (`False`). |
| `ForeignKey` | Relación muchos a uno | Vincula múltiples registros con un único registro de otro modelo. |
| `ManyToManyField(Animal)` | Relación muchos a muchos | Relaciona varias intervenciones con varios animales. |
| `unique=True` | Restricción `UNIQUE` | Impide repetir el valor en la base de datos (por ejemplo, el nombre). |
| `default=False` | Restricción `DEFAULT` | Establece un valor por defecto (la intervención no está completada inicialmente). |
| `MinLengthValidator(100)` | Validador de Django | Exige que el texto tenga al menos 100 caracteres. |
| `MinValueValidator(0)` | Validador de Django | Impide introducir valores numéricos inferiores a 0. |
| `MaxValueValidator(10)` | Validador de Django | Impide introducir valores numéricos superiores a 10. |

SABER GITHUB = 

| COMANDO DE GITHUB: | FUNCION |
|----------------------------------------------------| -- |
| git init | Inicializar Git |
| git status | Ver estado|
| git add . | Preparar cambios |
| git commit -m "mensaje" | Guardar cambios |
| git branch | Ver ramas |
| git switch -c feature/nombre | Crear rama y cambiar |
| git switch main | Volver a main |
| git merge feature/nombre | Fusionar ramas |
| git log --oneline	| = Ver historial |