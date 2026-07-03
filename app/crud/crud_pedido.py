from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.pedido import Pedido, DetallePedido, Carrito
from app.models.producto import Product

def crear_pedido(db: Session, usuario_id: int):
    carrito = db.query(Carrito).filter(Carrito.usuario_id == usuario_id).first()
    if not carrito or not carrito.items:
        raise HTTPException(status_code=400, detail="El carrito está vacío")

    total = 0.0
    detalles = []

    # Bloque transaccional: Validación de stock y cálculo
    for item in carrito.items:
        producto = db.query(Product).filter(Product.id == item.producto_id).with_for_update().first()
        
        if not producto or not producto.stock:
            raise HTTPException(status_code=400, detail=f"Stock insuficiente para {item.producto.name}")

        subtotal = producto.price * item.cantidad
        total += subtotal
        
        detalles.append(DetallePedido(
            producto_id=producto.id,
            cantidad=item.cantidad,
            subtotal=subtotal
        ))

    # Creación del pedido
    nuevo_pedido = Pedido(usuario_id=usuario_id, total=total, detalles=detalles)
    db.add(nuevo_pedido)
    
    # Limpieza del carrito
    for item in carrito.items:
        db.delete(item)
        
    db.commit()
    db.refresh(nuevo_pedido)
    return nuevo_pedido