from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.deps.deps import get_db, get_current_user
from app.models.usuario import User
from app.schemas.pedido import PedidoResponse
from app.crud import crud_pedido

router = APIRouter()

@router.post("/confirmar", response_model=PedidoResponse)
def confirmar_pedido(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud_pedido.crear_pedido(db, current_user.id)