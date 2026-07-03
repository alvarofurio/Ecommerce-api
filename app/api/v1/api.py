from fastapi import APIRouter
from app.api.v1 import auth, categorias, productos
from app.api.v1 import auth, categorias, productos, carrito, pedidos

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["Autenticación"])
api_router.include_router(categorias.router, prefix="/categorias", tags=["Categorías"])
api_router.include_router(productos.router, prefix="/productos", tags=["Productos"])
api_router.include_router(carrito.router, prefix="/carrito", tags=["Carrito"])
api_router.include_router(pedidos.router, prefix="/pedidos", tags=["Pedidos"])

