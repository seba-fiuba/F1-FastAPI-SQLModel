from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database import get_session
from models import Race

router = APIRouter(prefix="/carreras", tags=["Carreras"])


@router.get("/")
def obtener_carreras(session: Session = Depends(get_session)):
    statement = select(Race)
    carreras = session.exec(statement).all()
    return carreras
