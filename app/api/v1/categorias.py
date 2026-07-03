from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.deps.deps import get_db, requiere_admin
from app.schemas.categoria import CategoriaCreate, CategoriaResponse
from app.crud import crud_categoria
from app.models.categoria import Category

router = APIRouter()

# Solo admin puede crear categorías
@router.post("/", response_model=CategoriaResponse, dependencies=[Depends(requiere_admin)])
def crear_categoria(categoria: CategoriaCreate, db: Session = Depends(get_db)):
    # Verificación de unicidad
    db_categoria = db.query(Category).filter(Category.name == categoria.name).first()
    if db_categoria:
        raise HTTPException(status_code=400, detail="La categoría ya existe")
    
    return crud_categoria.crear_categoria(db=db, categoria=categoria)

# Lectura pública
@router.get("/", response_model=list[CategoriaResponse])
def listar_categorias(db: Session = Depends(get_db)):
    return crud_categoria.obtener_categorias(db)