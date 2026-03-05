from sqlmodel import create_engine, Session

# 1. Definimos la URL de la base de datos.
# Al usar solo el nombre del archivo, SQLite lo creará en la raíz de tu proyecto.
sqlite_file_name = "f1_data.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

# 2. Creamos el motor (engine).
# echo=True hace que veas en la terminal todo el SQL que se ejecuta por detrás (ideal para aprender).
# check_same_thread=False es una configuración específica que FastAPI necesita al trabajar con SQLite.
engine = create_engine(sqlite_url, echo=True, connect_args={"check_same_thread": False})


# 3. Generador de sesiones (El estándar de FastAPI)
def get_session():
    with Session(engine) as session:
        yield session
