from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.deps.deps import get_db, get_current_user
from app.models.usuario import User
from app.schemas.pedido import CarritoResponse, ItemCarritoCreate
from app.crud import crud_carrito

router = APIRouter()

@router.get("/", response_model=CarritoResponse)
def ver_carrito(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud_carrito.obtener_carrito(db, current_user.id)

@router.post("/items", response_model=CarritoResponse)
def agregar_al_carrito(item: ItemCarritoCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return crud_carrito.añadir_item(db, current_user.id, item)

@router.delete("/items/{item_id}")
def quitar_del_carrito(item_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    crud_carrito.eliminar_item(db, item_id)
    return {"mensaje": "Item eliminado"}