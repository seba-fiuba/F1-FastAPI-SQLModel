from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database import get_session
from models import Circuits

router = APIRouter(prefix="/circuitos", tags=["Circuitos"])


@router.get("/")
def obtener_pilotos(session: Session = Depends(get_session)):
    statement = select(Circuits)
    circuitos = session.exec(statement).all()
    return circuitos
