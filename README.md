🏎️ Mi API de F1 (Práctica de FastAPI)
Este es un proyecto que estoy armando para practicar FastAPI y SQLModel mientras curso en la facultad. La idea es bajar datos de la Fórmula 1 y guardarlos en una base de datos propia.

🛠️ Lo que estoy usando:
Python 3.14: La versión más nueva.

FastAPI: Para los endpoints.

SQLModel: Para no escribir el mismo modelo dos veces (valida con Pydantic y guarda con SQLAlchemy).

Alembic: Para manejar los cambios en las tablas sin borrar la base de datos cada vez.

SQLite: Donde guardo todo localmente (el archivo .db no se sube al repo).

🚀 Cómo hacerlo andar:
Crear el entorno: python -m venv .venv y activarlo con source .venv/bin/activate.

Instalar todo: pip install -r requirements.txt.

Crear las tablas: alembic upgrade head.

Cargar los datos: python backend/poblar_db.py.

Correr la API: fastapi dev main.py.

📌 Notas para mí:
La documentación automática está en /docs.

Acordate de correr las migraciones si agregás columnas en models.py.

Los datos vienen de la API de Jolpica.
