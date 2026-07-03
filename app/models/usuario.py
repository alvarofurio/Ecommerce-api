from sqlalchemy import Column, Integer, String, Boolean
from app.db.database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String(50))
    email = Column(String(100), unique=True, index=True)
    password = Column(String(100))
    es_admin = Column(Boolean, default=False)
    carrito = relationship("Carrito", back_populates="usuario", uselist=False)
    pedidos = relationship("Pedido", back_populates="usuario")