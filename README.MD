ACTIVAR ENTORNO VIRTUAL >> source venv/bin/activate
DESACTIVAR ENTORNO VIRTUAL >> deactivate

CREAR APLICACIONES >> python manage.py startapp X 

CREAR LA BASE DE DATOS >> python manage.py makemigrations | python manage.py migrate

ARRANCAR SERVER >> python manage.py runserver

| Campo Django | Equivalente SQL / Tipo de relación |
| :--- | :--- |
| `CharField` | `VARCHAR` |
| `TextField` | `TEXT` |
| `IntegerField` | `INTEGER` |
| `FloatField` | `REAL` |
| `DateField` | `DATE` |
| `BooleanField` | `BOOLEAN` |
| `ForeignKey` | Relación muchos a uno |
| `ManyToManyField` | Relación muchos a muchos |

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