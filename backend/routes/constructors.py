from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database import get_session
from models import Constructors

router = APIRouter(prefix="/Constructores", tags=["Constructores"])


@router.get("/")
def obtener_pilotos(session: Session = Depends(get_session)):
    statement = select(Constructors)
    constructores = session.exec(statement).all()
    return constructores
