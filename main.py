from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.v1.api import api_router
from app.db.init_db import init_db

# Evento de ciclo de vida para inicializar la BD al arrancar
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="E-commerce API",
    description='''
    API RESTful para un sistema de e-commerce. 
    
    Incluye:
    - Autenticación con Jwt.
    - Administración de productos y categorías.
    - Carrito de compra.
    - Gestión de pedidos.
    ''',
    version="1.0.0",
    contact ={
        "name": "Álvaro Furió Agustí - Backend Developer",
        "email": "alvarofurio04@gmail.com",
        "url":"https://github.com/alvarofurio"
    },
    lifespan=lifespan
)
app.include_router(api_router, prefix="/api/v1")