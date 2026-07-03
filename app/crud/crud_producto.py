from sqlalchemy.orm import Session
from app.models.producto import Product
from app.schemas.producto import ProductoCreate

def obtener_productos(db: Session):
    return db.query(Product).all()

def crear_producto(db: Session, producto: ProductoCreate):
    nuevo_producto = Product(
        name=producto.name,
        price=producto.price,
        stock=producto.stock,
        category_id=producto.category_id
    )
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    return nuevo_producto