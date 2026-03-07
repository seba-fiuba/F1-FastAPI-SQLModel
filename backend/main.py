from fastapi import FastAPI, Depends
from sqlmodel import Session, select

# Importamos lo que construimos en los otros archivos
from database import get_session
from models import Drivers, Circuits, Constructors

app = FastAPI()


@app.get("/")
def read_root():
    return {"mensaje": "¡API de F1 en línea y funcionando!"}


# Nuevo endpoint para obtener todos los pilotos
@app.get("/pilotos/")
def obtener_pilotos(session: Session = Depends(get_session)):

    statement = select(Drivers)

    pilotos = session.exec(statement).all()

    return pilotos


@app.get("/circuitos")
def obtener_circuitos(session: Session = Depends(get_session)):

    statement = select(Circuits)

    circuitos = session.exec(statement).all()
    return circuitos


@app.get("/constructores")
def obtener_constructores(session: Session = Depends(get_session)):
    statement = select(Constructors)
    constructores = session.exec(statement).all()
    return constructores
