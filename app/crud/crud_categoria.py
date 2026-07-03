from sqlalchemy.orm import Session
from app.models.categoria import Category
from app.schemas.categoria import CategoriaCreate

def obtener_categorias(db: Session):
    return db.query(Category).all()

def crear_categoria(db: Session, categoria: CategoriaCreate):
    nueva_categoria = Category(name=categoria.name)
    db.add(nueva_categoria)
    db.commit()
    db.refresh(nueva_categoria)
    return nueva_categoria