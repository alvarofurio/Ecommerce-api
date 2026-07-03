from pydantic import BaseModel
from datetime import datetime
from typing import List
from app.schemas.producto import ProductoResponse

# --- CARRITO ---
class ItemCarritoCreate(BaseModel):
    producto_id: int
    cantidad: int = 1

class ItemCarritoResponse(BaseModel):
    id: int
    producto: ProductoResponse
    cantidad: int
    class Config:
        from_attributes = True

class CarritoResponse(BaseModel):
    id: int
    items: List[ItemCarritoResponse] = []
    class Config:
        from_attributes = True

# --- PEDIDO ---
class DetallePedidoResponse(BaseModel):
    id: int
    producto: ProductoResponse
    cantidad: int
    subtotal: float
    class Config:
        from_attributes = True

class PedidoResponse(BaseModel):
    id: int
    fecha: datetime
    total: float
    detalles: List[DetallePedidoResponse] = []
    class Config:
        from_attributes = True