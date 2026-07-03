from sqlalchemy.orm import Session
from app.models.pedido import Carrito, ItemCarrito
from app.schemas.pedido import ItemCarritoCreate

def obtener_carrito(db: Session, usuario_id: int):
    carrito = db.query(Carrito).filter(Carrito.usuario_id == usuario_id).first()
    if not carrito:
        carrito = Carrito(usuario_id=usuario_id)
        db.add(carrito)
        db.commit()
        db.refresh(carrito)
    return carrito

def añadir_item(db: Session, usuario_id: int, item: ItemCarritoCreate):
    carrito = obtener_carrito(db, usuario_id)
    item_existente = db.query(ItemCarrito).filter(
        ItemCarrito.carrito_id == carrito.id,
        ItemCarrito.producto_id == item.producto_id
    ).first()

    if item_existente:
        item_existente.cantidad += item.cantidad
    else:
        nuevo_item = ItemCarrito(carrito_id=carrito.id, producto_id=item.producto_id, cantidad=item.cantidad)
        db.add(nuevo_item)
    
    db.commit()
    db.refresh(carrito)
    return carrito

def eliminar_item(db: Session, item_id: int):
    item = db.query(ItemCarrito).filter(ItemCarrito.id == item_id).first()
    if item:
        db.delete(item)
        db.commit()
    return item