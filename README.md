# Backend — Gestor de Tareas

API REST desarrollada con Flask para gestionar tareas. Pensada para desplegarse en Render con base de datos PostgreSQL en Neon Tech.

## Tecnologias

- Python 3
- Flask 3
- Flask-SQLAlchemy
- Flask-CORS
- Gunicorn
- PostgreSQL (Neon Tech en produccion) / SQLite (desarrollo local)
- python-dotenv

## Requisitos previos

- Python 3.10 o superior
- pip

## Instalacion local

```bash
# 1. Clonar el repositorio
git clone https://github.com/tu-usuario/tu-repo.git
cd tu-repo

# 2. Crear y activar el entorno virtual
python3 -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar variables de entorno
cp .env.example .env
# Editar .env con tus valores reales

# 5. Levantar el servidor de desarrollo
python app.py
```

El servidor queda disponible en `http://localhost:5000`.

## Variables de entorno

Copia `.env.example` como `.env` y completa los valores. El archivo `.env` nunca debe subirse a Git.

| Variable          | Descripcion                                              | Ejemplo                        |
|-------------------|----------------------------------------------------------|--------------------------------|
| `DATABASE_URL`    | Cadena de conexion PostgreSQL (Neon Tech)                | `postgresql://usuario:pass@...`|
| `ALLOWED_ORIGINS` | Dominios permitidos para CORS, separados por coma        | `http://localhost:4321`        |
| `FLASK_DEBUG`     | Modo debug de Flask (`true` solo en desarrollo)          | `false`                        |
| `PORT`            | Puerto en que escucha el servidor                        | `5000`                         |

## Endpoints

Base URL: `/api`

| Metodo   | Ruta               | Descripcion                        |
|----------|--------------------|------------------------------------|
| `GET`    | `/health`          | Verifica que la API esta activa    |
| `GET`    | `/tasks`           | Lista todas las tareas             |
| `POST`   | `/tasks`           | Crea una nueva tarea               |
| `GET`    | `/tasks/<id>`      | Obtiene una tarea por ID           |
| `PUT`    | `/tasks/<id>`      | Actualiza una tarea                |
| `DELETE` | `/tasks/<id>`      | Elimina una tarea                  |

### Ejemplo de cuerpo para POST / PUT

```json
{
  "title": "Titulo de la tarea",
  "description": "Descripcion opcional",
  "completed": false
}
```

### Respuesta exitosa (tarea)

```json
{
  "id": 1,
  "title": "Titulo de la tarea",
  "description": "Descripcion opcional",
  "completed": false
}
```

## Despliegue en Render

1. Crear un nuevo servicio **Web Service** en [render.com](https://render.com).
2. Conectar el repositorio de GitHub.
3. Configurar:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`
4. Agregar las variables de entorno (`DATABASE_URL`, `ALLOWED_ORIGINS`, `FLASK_DEBUG`, `PORT`) en la seccion **Environment** del servicio.

## Estructura del proyecto

```
backend-flask/
├── app.py               # Punto de entrada
├── requirements.txt     # Dependencias
├── .env.example         # Plantilla de variables de entorno
├── .gitignore
└── src/
    ├── __init__.py      # Factory de la aplicacion (create_app)
    ├── extensions.py    # Instancias de db y cors
    ├── models.py        # Modelo Task
    └── routes/
        └── tasks.py     # Blueprint con todos los endpoints
```
