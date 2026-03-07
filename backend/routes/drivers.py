from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database import get_session
from models import Drivers

router = APIRouter(prefix="/pilotos", tags=["Pilotos"])


@router.get("/")
def obtener_pilotos(session: Session = Depends(get_session)):
    statement = select(Drivers)
    pilotos = session.exec(statement).all()
    return pilotos
