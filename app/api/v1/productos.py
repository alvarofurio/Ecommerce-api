from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.deps.deps import get_db, requiere_admin
from app.schemas.producto import ProductoCreate, ProductoResponse
from app.crud import crud_producto

router = APIRouter()

# Solo un administrador puede crear productos
@router.post("/", response_model=ProductoResponse, dependencies=[Depends(requiere_admin)])
def crear_producto(producto: ProductoCreate, db: Session = Depends(get_db)):
    return crud_producto.crear_producto(db=db, producto=producto)

# Lectura pública (sin dependencias de admin)
@router.get("/", response_model=list[ProductoResponse])
def listar_productos(db: Session = Depends(get_db)):
    return crud_producto.obtener_productos(db)