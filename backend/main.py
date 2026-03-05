from fastapi import FastAPI, Depends
from sqlmodel import Session, select

# Importamos lo que construimos en los otros archivos
from database import get_session
from models import Driver

app = FastAPI()


@app.get("/")
def read_root():
    return {"mensaje": "¡API de F1 en línea y funcionando!"}


# Nuevo endpoint para obtener todos los pilotos
@app.get("/pilotos/")
def obtener_pilotos(session: Session = Depends(get_session)):
    # select(Driver) es el equivalente en SQLModel a hacer "SELECT * FROM driver"
    statement = select(Driver)

    # Ejecutamos la consulta y pedimos todos los resultados (.all())
    pilotos = session.exec(statement).all()

    return pilotos
